#include<iostream>
#include<string>
#include<cctype>
using namespace std;

bool password_checker(string password) {
    bool hasUpper = false, hasLower = false, hasDigit = false, hasSymbol = false;

    if (password.length() < 8) {
        return false;   // length hi short hai, aage check karne ki zaroorat nahi
    }

    for (int i = 0; i < password.length(); i++) {
        char character = password[i];

        if (isupper(character)) hasUpper = true;
        if (islower(character)) hasLower = true;
        if (isdigit(character)) hasDigit = true;
        if (ispunct(character)) hasSymbol = true;
    }

    // Sab 4 types hone chahiye tabhi true
    if (hasUpper && hasLower && hasDigit && hasSymbol) {
        return true;
    } else {
        return false;
    }
}

int main() {
    string password;
    cout << "Enter Password: ";
    cin >> password;

    if (password_checker(password)) {
        cout << "Password saved" << endl;
    } else {
        cout << "Password length must be at least 8 char" << endl;
        cout << "atleast one capital letter" << endl;
        cout << "one special character" << endl;
        cout << "atleast one lowercase char" << endl;
        cout << "atleast one digit" << endl;
    }

    return 0;
}