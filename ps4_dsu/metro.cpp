#include <iostream>
#include <vector>

using namespace std; 

int main() {

    int n, s;
    cin >> n >> s;                

    vector<int> a(n); 
    vector<int> b(n); 
    for (int i = 0; i < n; i++) {
        cin >> a[i];              
    }
    for (int i = 0; i < n; i++) {
        cin >> b[i];              
    }

    // bob cant move
    if (a[0] == 0) {
        cout << "no \n";
        return 0;
    }
    // alice station is closed
    if (a[s-1] == 0 && b[s-1] == 0) {
        cout << "no \n";
        return 0;
    }
    // check if bob can go to alice without transfers
    if (a[s-1] == 1){
        cout << "yes \n";
        return 0;
    }
    // if only one of alice's station is open
    // if a[s-1] == 0 but b[s-1] == 1, bob should go to track1 open > s, then take t2
    // another statement is not needed if b[s-1] is closed if a[s-1] is open since bob can g straight
    // just write a for loop that checks stations after alice and stop if a[x] and b[x} are open so bob can go and transfer
    if (a[s-1] == 0 && b[s-1] == 1) {
        for (int x = s; x < n; x++) {
            if (a[x] == 1 && b[x] == 1){
                cout << "yes \n";
                return 0;
            }
        }
    }
    cout << "no \n"; 
}



