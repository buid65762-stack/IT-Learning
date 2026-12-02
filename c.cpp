#include <iostream>
using namespace std;
int* daoMang(int *a, int n) {
    if (a == nullptr || n <=0) {
        return nullptr;
    }
    int *res = new int[n];
    for (int i = 0; i < n; i++) {
        *(res + i) = *(a + (n - 1 - i));
    }

    return res;
}

int main() {
    int a[5] = {10, 20, 30, 40, 50};
    int n = 5;

    int *b = daoMang(a, n);

    if (b != nullptr) {
        cout << "Mang dao nguoc: ";
        for (int i = 0; i < n; i++) {
            cout << *(b + i) << " ";
        }
        cout << "\n";
        delete[] b;
        b = nullptr;
    }

    return 0;
}