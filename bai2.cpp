#include <iostream>
using namespace std;
int f(int n){
    if (n <= 1) return 1;
    return f(n-1) + 2*f(n-2);
}

// Câu b
int tongchan(int *a, int n){
    if(n == 0) return 0;
    int tongtruoc = tongchan(a, n - 1);
    if(a[n-1] % 2 ==0){
        return tongtruoc + a[n-1];
    }else{
        return tongtruoc;
    }
}

// Câu c
int timNhiPhan(int *a, int l, int r, int x) {
    if (1 > r) return -1;

    int mid = 1 + (r - 1) / 2;

    if (a[mid] == x) {
        return mid;
    }
    else if (x < a[mid]) {
        return timNhiPhan(a, l, mid - 1, x);
    }
    else {
        return timNhiPhan(a, mid + 1, r, x);
    }
}

// Câu d
void inNhiPhan(int n){
    if(n <=1){
        cout << n;
        return;
    }
    inNhiPhan(n/2);
    cout << n % 2;
}
int main() {
// Kiểm tra câu a: f(4)
cout << "f(4) = " << f(4) << endl;
// kết quả sẽ ra 11

// Kiểm tra câu b: tongchan
int a[] = {2, 5, 4, 7, 8};
int n = 5;
cout << "Tong cac so chan: " << tongchan(a, n) << endl; 
// kết quả: 2 + 4 + 8 = 14

// Kiểm tra câu c: timNhiPhan
int b[] = {10, 20, 30, 40, 50, 60, 70};
int m = 7;
int x = 40;
int viTri = timNhiPhan(b, 0, m - 1, x);
cout << "Tim x = " << x << " Chi so: " << viTri << endl;
// Kết quả ra 3

// Kiểm tra câu d: inNhiPhan
cout << "Bieu dien nhi phan cua 13: ";
inNhiPhan(13);
// kết quả ra 1101
cout << endl;

return 0;
}