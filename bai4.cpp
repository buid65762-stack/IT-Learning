#include <iostream>
using namespace std;

struct Node {
    int data;
    Node *next;
};

// Câu a: đếm số nút bằng đệ quy
int demNut(Node *head) {
    if (head == NULL)
        return 0;
    return 1 + demNut(head->next);
}

// Câu b: In ngược danh sách bằng đệ quy
void inNguoc(Node *head) {
    if (head == NULL)
        return;
    inNguoc(head->next);
    cout << head->data << " ";
}

// Câu c: Giải phóng toàn bộ danh sách bằng đệ quy
void giaiPhong(Node *head) {
    if (head == NULL)
        return;
    giaiPhong(head->next);
    delete head;
}

// Hàm phụ để test thử
Node* themDau(Node *head, int x) {
    Node *p = new Node;
    p->data = x;
    p->next = head;
    return p;
}

int main() {
    Node *head = NULL;
    for (int i = 5; i >= 1; i--)
        head = themDau(head, i);

    cout << "So nut: " << demNut(head) << endl;

    cout << "In nguoc: ";
    inNguoc(head);
    cout << endl;

    giaiPhong(head);
    head = NULL;
    cout << "So nut sau khi giai phong: " << demNut(head) << endl;

    return 0;
}