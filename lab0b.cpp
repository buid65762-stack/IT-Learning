#include <iostream>
using namespace std;
void timMinMax(int *a, int n, int *min, int *max){
    *min = *a;
    *max = *a;

    for(int *p = a+1; p < a + n; p++){
        if(*p < *min){
            *min = *p;
              }
        if(*p > *max){
            *max = *p;
        }
    }
}
int main() {

    int a[5] = {10,20,30,40,50};
    int *p = a + 1 , *q = &a[4];
    *p += 5;
    *(q - 1) = *p * 2;
    p++;
    printf("%d %d %d",*p,(int)(q-p),a[3]);
    cout << endl;
    int min_val, max_val;

    timMinMax(a, 5, &min_val, &max_val);
    printf("Min %d, Max: %d\n", min_val, max_val);
    return 0;
}
// In ra là Min 10, Max 50