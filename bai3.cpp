#include <iostream>
#include <string>
using namespace std;
// Câu a
struct Sinhvien {
    string msv;
    string hoten;
    float diemtb;
};
// Câu b
Sinhvien* nhapDS(int &n) {
    cout << "Nhap so luong n";
    cin >> n;
    Sinhvien *ds = new Sinhvien[n];
    for (int i = 0; i < n; i++) {
        cout << "Nhap sinh vien thu " << i + 1;
        cout << "Nhap msv";
        cin >> ds[i].msv;
        cout << "Nhap ho ten";
        cin.ignore();
        getline(cin, ds[i].hoten);
        cout << "Nhap diem tb: ";
        cin >> ds[i].diemtb;
    }
    return ds;
}

// Câu c
Sinhvien* timMax(Sinhvien *ds, int n){
    Sinhvien *maxSV = ds;
    for(int i=1; i < n - 1;i++){
        if(ds[i].diemtb > maxSV->diemtb){
            maxSV = &ds[i];
        }
    }
    return maxSV;
}
// Câu d
void sapxep(Sinhvien *ds, int n){
    for(int i = 0; i < n; i++){
        for(int j = i + 1; j < n;j++){
            bool canDoicho = (ds[i].diemtb < ds[j].diemtb);

            if(ds[i].diemtb == ds[j].diemtb && ds[i].hoten > ds[j].hoten){
                canDoicho = true;
            }
            if (canDoicho){
                Sinhvien temp = ds[i];
                ds[j] = ds[j];
                ds[j] = temp;
            }
        }
        }
    }
int main() {
    int n = 0;
    Sinhvien *ds = nhapDS(n);
    if (ds == nullptr) {
        cout << "So luong sinh vien khong hop le!\n";
        return 0;
    };
    
    Sinhvien *svmax = timMax(ds,n);
    if (svmax != nullptr) {
        cout << "\n SINH VIEN CO DIEM CAO NHAT \n";
        cout << "MSV: " << svmax->msv << " - Ho ten: " << svmax->hoten
             << " - Diem TB: " << svmax->diemtb << "\n";
    };

    sapxep(ds, n);
    cout << "\n DANH SACH SAU KHI SAP XEP \n";



    delete[] ds;
    ds = nullptr;

    return 0;
}
