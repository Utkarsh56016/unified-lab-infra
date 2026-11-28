import ctypes as C
import os
os.environ["CUDA_CACHE_DISABLE"] = "1"
lib = C.CDLL("libcuda.so.1")
I, U, P, D, Z = C.c_int, C.c_uint, C.c_void_p, C.c_uint64, C.c_size_t

def call(name, types, *args):
    f = getattr(lib, name)
    f.argtypes = types
    f.restype = I
    rc = f(*args)
    if rc:
        raise RuntimeError(f"{name}: CUDA result {rc}")

ptx = b"""
.version 7.0
.target sm_80
.address_size 64
.visible .entry add_seven(.param .u64 buf) {
    .reg .b32 %r<3>;
    .reg .b64 %rd<4>;
    ld.param.u64 %rd1, [buf];
    mov.u32 %r1, %tid.x;
    mul.wide.u32 %rd2, %r1, 4;
    add.u64 %rd3, %rd1, %rd2;
    ld.global.u32 %r2, [%rd3];
    add.u32 %r2, %r2, 7;
    st.global.u32 [%rd3], %r2;
    ret;
}
"""
call("cuInit", [U], 0)
count, dev, ver = I(), I(), I()
call("cuDeviceGetCount", [C.POINTER(I)], C.byref(count))
if count.value != 1:
    raise RuntimeError("Expected one CUDA device")
call("cuDeviceGet", [C.POINTER(I), I], C.byref(dev), 0)
call("cuDriverGetVersion", [C.POINTER(I)], C.byref(ver))
print("CUDA_DRIVER_API_VERSION=" + str(ver.value), flush=True)
ctx, module, fn, ptr = P(), P(), P(), D()
call("cuCtxCreate_v2", [C.POINTER(P), U, I], C.byref(ctx), 0, dev)
try:
    data = (U * 256)(*range(256))
    out = (U * 256)()
    nbytes = C.sizeof(data)
    call("cuMemAlloc_v2", [C.POINTER(D), Z], C.byref(ptr), nbytes)
    call("cuMemcpyHtoD_v2", [D, P, Z], ptr, C.cast(data, P), nbytes)
    image = C.create_string_buffer(ptx)
    call("cuModuleLoadData", [C.POINTER(P), P], C.byref(module), C.cast(image, P))
    call("cuModuleGetFunction", [C.POINTER(P), P, C.c_char_p], C.byref(fn), module, b"add_seven")
    params = (P * 1)(C.cast(C.byref(ptr), P))
    call("cuLaunchKernel", [P, U,U,U, U,U,U, U,P,C.POINTER(P),C.POINTER(P)],
         fn, 1,1,1, 256,1,1, 0,None,params,None)
    call("cuCtxSynchronize", [])
    call("cuMemcpyDtoH_v2", [P,D,Z], C.cast(out, P), ptr, nbytes)
    if list(out) != [i + 7 for i in range(256)]:
        raise RuntimeError("CUDA output mismatch")
    print(f"CUDA_RESULT=PASS elements=256 bytes={nbytes} first={out[0]} last={out[-1]} checksum={sum(out)}", flush=True)
finally:
    # Context destruction also releases any remaining context allocations/modules.
    call("cuCtxDestroy_v2", [P], ctx)
print("CUDA_CONTEXT_DESTROYED=PASS", flush=True)
