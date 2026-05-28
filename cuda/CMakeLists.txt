cmake_minimum_required(VERSION 3.20)
project(SlurmCudaMatmul LANGUAGES CXX)

set(CMAKE_CXX_STANDARD 17)
set(CMAKE_CXX_STANDARD_REQUIRED ON)

option(ENABLE_CUDA "Build GPU kernel" ON)

if(ENABLE_CUDA AND CMAKE_CUDA_COMPILER)
    enable_language(CUDA)
    set(CMAKE_CUDA_ARCHITECTURES "80;86;89")
    add_executable(matmul_gpu matmul.cu)
    target_compile_options(matmul_gpu PRIVATE $<$<COMPILE_LANGUAGE:CUDA>:--use_fast_math -O3 -Xcompiler -O3>)
else()
    message(WARNING "CUDA compiler not found or ENABLE_CUDA=OFF, skipping GPU build.")
endif()

add_executable(matmul_cpu matmul_cpu.cpp)
target_compile_options(matmul_cpu PRIVATE -O3 -march=native)
