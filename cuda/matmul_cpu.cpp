#include <iostream>
#include <vector>
#include <string>
#include <chrono>

int main(int argc, char** argv) {
    int N = 1024;
    if (argc > 2 && std::string(argv[1]) == "--size") {
        N = std::stoi(argv[2]);
    }

    std::vector<float> h_A(N * N, 1.0f);
    std::vector<float> h_B(N * N, 2.0f);
    std::vector<float> h_C(N * N, 0.0f);

    auto start = std::chrono::high_resolution_clock::now();

    for (int i = 0; i < N; ++i) {
        for (int k = 0; k < N; ++k) {
            float a_ik = h_A[i * N + k];
            for (int j = 0; j < N; ++j) {
                h_C[i * N + j] += a_ik * h_B[k * N + j];
            }
        }
    }

    auto stop = std::chrono::high_resolution_clock::now();
    std::chrono::duration<float, std::milli> duration = stop - start;
    float ms = duration.count();

    double gflops = (2.0 * N * N * N) / (ms / 1000.0) / 1e9;
    std::cout << "{\"N\":" << N << ",\"time_ms\":" << ms << ",\"gflops\":" << gflops << ",\"tile_size\":null}\n";

    return 0;
}
