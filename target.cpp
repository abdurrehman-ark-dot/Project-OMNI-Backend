#include <iostream>
#include <string> // Modern safe memory allocation

using namespace std;

void checkDeviceInput(const string& input) {
    // Variables are now protected by dynamic heap allocation boundaries
    bool isAdmin = false; 

    // No strcpy. No fixed buffers. The system adapts to the payload size automatically.
    cout << "Secure Input Received. Size: " << input.length() << " bytes." << endl;

    // The logic is mathematically isolated from the input data
    if (isAdmin) {
        cout << "\n[!] ROOT ACCESS GRANTED. SYSTEM COMPROMISED!" << endl;
    } else {
        cout << "Access Denied. Node Secure." << endl;
    }
}

int main(int argc, char *argv[]) {
    if (argc < 2) {
        cout << "Usage: ./target <input_string>" << endl;
        return 1;
    }
    checkDeviceInput(argv[1]);
    return 0;
}

