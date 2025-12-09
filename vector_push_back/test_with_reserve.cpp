#include <iostream>
#include <vector>
#include <chrono>
#include <cstdlib>   // for std::atoi

int main(int argc, char* argv[]) {
    // Default to 100 million elements
    int numElements = 100'000'000;

    // If user provides an argument, override the default
    if (argc >= 2) {
        numElements = std::stoi(argv[1]);
    }

    //std::cout << "Running WITH reserve with " << numElements << " elements...\n";

    std::vector<int> v;
    v.reserve(numElements);  // pre-allocate memory

    auto start = std::chrono::high_resolution_clock::now();

    for (int i = 0; i < numElements; ++i) {
        v.push_back(i);
    }

    auto end = std::chrono::high_resolution_clock::now();
    std::chrono::duration<double> elapsed = end - start;

    std::cout <<elapsed.count() << std::endl;
}

