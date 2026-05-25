// Student Assignment Tracker
// Programming Fundamentals Project

#include <iostream>
#include <fstream>
#include <string>
#include <ctime>
#include <iomanip>
#include <limits>
using namespace std;

const int MAX_LOGS = 50;
const int MAX_TASKS = 10;
const int MAX_ATTEMPTS = 3;
const string LOG_FILE = "history.csv";

string assignmentNames[MAX_LOGS];
double timeSpent[MAX_LOGS];
string logDates[MAX_LOGS];
int totalLogs = 0;

string predefinedTasks[MAX_TASKS] = {
    "Mathematics Homework",
    "Physics Lab Report",
    "English Essay Writing",
    "Computer Science Project",
    "History Research Paper",
    "Chemistry Problem Set",
    "Biology Diagrams",
    "Economics Case Study",
    "Statistics Assignment",
    "Programming Practice"
};

void displayBanner();
void displayUserGuide();
void displayMainMenu();
bool loginSystem();
void startNewLog();
void viewPastLogs();
void viewPredefinedTasks();
void displayProjectDetails();
void displaySessionSummary();
void saveLogToFile(string name, double seconds, string date);
void printSeparator(char symbol, int length);
void formatTime(double totalSec, int *h, int *m, int *s);
string getCurrentDateTime();
double calculateDuration(time_t start, time_t end);
bool readInteger(int &value);
void waitForEnter();
string escapeCSV(string value);

int main()
{
    displayBanner();

    if (!loginSystem())
    {
        cout << "\n [!] Too many failed attempts. Access denied.\n" << endl;
        return 0;
    }

    displayUserGuide();

    int choice = 0;
    do
    {
        displayMainMenu();
        cout << " Enter your choice (1-5): ";

        if (!readInteger(choice))
        {
            cout << "\n [!] Please enter a valid number.\n" << endl;
            continue;
        }

        switch (choice)
        {
        case 1:
            startNewLog();
            break;
        case 2:
            viewPastLogs();
            break;
        case 3:
            viewPredefinedTasks();
            break;
        case 4:
            displayProjectDetails();
            break;
        case 5:
            displaySessionSummary();
            cout << "\nThank you for using the Assignment Tracker. Goodbye!\n" << endl;
            break;
        default:
            cout << "\n [!] Invalid choice. Please select 1 to 5.\n" << endl;
        }

    } while (choice != 5);

    return 0;
}

bool readInteger(int &value)
{
    cin >> value;

    if (cin.fail())
    {
        cin.clear();
        cin.ignore(numeric_limits<streamsize>::max(), '\n');
        return false;
    }

    cin.ignore(numeric_limits<streamsize>::max(), '\n');
    return true;
}

void waitForEnter()
{
    cout << "\nPress ENTER to return to Main Menu...";
    cin.get();
}

void printSeparator(char symbol, int length)
{
    for (int i = 0; i < length; i++)
        cout << symbol;

    cout << endl;
}

string escapeCSV(string value)
{
    string result = "";
    bool quotesNeeded = false;

    for (int i = 0; i < (int)value.length(); i++)
    {
        if (value[i] == '"')
        {
            result += "\"\"";
            quotesNeeded = true;
        }
        else
        {
            if (value[i] == ',')
                quotesNeeded = true;

            result += value[i];
        }
    }

    if (quotesNeeded)
        return "\"" + result + "\"";

    return result;
}

void displayBanner()
{
    printSeparator('=', 50);
    cout << "\n       STUDENT ASSIGNMENT TRACKER\n" << endl;
    cout << "       Academic Activity Logger\n" << endl;
    printSeparator('=', 50);
}

bool loginSystem()
{
    string correctUser = "student";
    string correctPass = "password123";
    string username, password;
    int attempts = 0;

    cout << "\n--- Login ---" << endl;
    cout << "Username: student | Password: password123\n" << endl;

    while (attempts < MAX_ATTEMPTS)
    {
        cout << "Username: ";
        cin >> username;

        cout << "Password: ";
        cin >> password;
        cin.ignore(numeric_limits<streamsize>::max(), '\n');

        if (username == correctUser && password == correctPass)
        {
            cout << "\nLogin successful. Welcome, " << username << "!\n" << endl;
            return true;
        }

        attempts++;
        if (attempts < MAX_ATTEMPTS)
            cout << "\nWrong username or password. Try again.\n" << endl;
    }

    return false;
}

void displayUserGuide()
{
    printSeparator('=', 50);
    cout << "\nHow to use this tracker\n" << endl;
    cout << "1. Start a new assignment log." << endl;
    cout << "2. Enter your assignment name or select one from the list." << endl;
    cout << "3. Press ENTER to start and stop the timer." << endl;
    cout << "4. The record will be saved in history.csv.\n" << endl;
    printSeparator('=', 50);

    cout << "\nPress ENTER to continue...";
    cin.get();
}

void displayMainMenu()
{
    printSeparator('=', 50);
    cout << "\nMAIN MENU\n" << endl;
    cout << "1. Start New Assignment Log" << endl;
    cout << "2. View Past Logs" << endl;
    cout << "3. View Predefined Assignments" << endl;
    cout << "4. Project Details" << endl;
    cout << "5. Exit" << endl;
    printSeparator('-', 50);
}

string getCurrentDateTime()
{
    time_t now = time(0);
    tm *localTime = localtime(&now);

    char dateTime[80];
    strftime(dateTime, sizeof(dateTime), "%Y-%m-%d %H:%M:%S", localTime);

    return string(dateTime);
}

double calculateDuration(time_t start, time_t end)
{
    return difftime(end, start);
}

void formatTime(double totalSec, int *h, int *m, int *s)
{
    int total = (int)totalSec;

    *h = total / 3600;
    *m = (total % 3600) / 60;
    *s = total % 60;
}

void saveLogToFile(string name, double seconds, string date)
{
    ofstream file(LOG_FILE.c_str(), ios::app);

    if (!file)
    {
        cout << "\nCould not open the history file.\n" << endl;
        return;
    }

    int h, m, s;
    formatTime(seconds, &h, &m, &s);

    file << escapeCSV(name) << ","
         << date << ","
         << h << "h " << m << "m " << s << "s,"
         << seconds << " sec" << endl;

    file.close();
    cout << "\nLog saved in " << LOG_FILE << ".\n" << endl;
}

void startNewLog()
{
    char again;

    do
    {
        if (totalLogs >= MAX_LOGS)
        {
            cout << "\nSession log limit reached.\n" << endl;
            return;
        }

        printSeparator('=', 50);
        cout << "\nStart New Assignment Log\n" << endl;
        cout << "1. Enter custom assignment name" << endl;
        cout << "2. Choose from predefined list" << endl;
        cout << "Choice: ";

        int nameChoice;
        string assignmentName;

        if (!readInteger(nameChoice))
            nameChoice = 0;

        if (nameChoice == 1)
        {
            cout << "Assignment name: ";
            getline(cin, assignmentName);

            if (assignmentName == "")
                assignmentName = "General Assignment";
        }
        else if (nameChoice == 2)
        {
            string *taskPtr = predefinedTasks;

            cout << endl;
            for (int i = 0; i < MAX_TASKS; i++)
                cout << i + 1 << ". " << *(taskPtr + i) << endl;

            cout << "\nSelect assignment number: ";
            int selectedTask;

            if (readInteger(selectedTask) && selectedTask >= 1 && selectedTask <= MAX_TASKS)
                assignmentName = predefinedTasks[selectedTask - 1];
            else
                assignmentName = "General Assignment";
        }
        else
        {
            assignmentName = "General Assignment";
        }

        cout << "\nAssignment: " << assignmentName << endl;
        cout << "Press ENTER to start timer...";
        cin.get();

        time_t startTime = time(0);
        string startDate = getCurrentDateTime();

        cout << "Timer started at: " << startDate << endl;
        cout << "Press ENTER to stop timer...";
        cin.get();

        time_t endTime = time(0);
        string endDate = getCurrentDateTime();
        double seconds = calculateDuration(startTime, endTime);

        int h, m, s;
        formatTime(seconds, &h, &m, &s);

        printSeparator('-', 50);
        cout << "Assignment : " << assignmentName << endl;
        cout << "Started at : " << startDate << endl;
        cout << "Stopped at : " << endDate << endl;
        cout << "Duration   : " << h << "h " << m << "m " << s << "s" << endl;
        printSeparator('-', 50);

        assignmentNames[totalLogs] = assignmentName;
        timeSpent[totalLogs] = seconds;
        logDates[totalLogs] = endDate;
        totalLogs++;

        saveLogToFile(assignmentName, seconds, endDate);

        cout << "Log another assignment? (y/n): ";
        cin >> again;
        cin.ignore(numeric_limits<streamsize>::max(), '\n');

    } while (again == 'y' || again == 'Y');
}

void viewPastLogs()
{
    ifstream file(LOG_FILE.c_str());

    printSeparator('=', 50);
    cout << "\nPast Logs\n" << endl;

    if (!file)
    {
        cout << "No history file found yet.\n" << endl;
        waitForEnter();
        return;
    }

    string line;
    int count = 0;

    while (getline(file, line))
    {
        if (line == "")
            continue;

        count++;
        cout << setw(2) << count << ". " << line << endl;
    }

    file.close();

    if (count == 0)
        cout << "No records found.\n" << endl;
    else
        cout << "\nTotal records: " << count << endl;

    waitForEnter();
}

void viewPredefinedTasks()
{
    printSeparator('=', 50);
    cout << "\nPredefined Assignments\n" << endl;

    string *taskPtr = predefinedTasks;
    for (int i = 0; i < MAX_TASKS; i++)
        cout << i + 1 << ". " << *(taskPtr + i) << endl;

    waitForEnter();
}

void displayProjectDetails()
{
    printSeparator('=', 50);
    cout << "\nProject Details\n" << endl;
    cout << "Project  : Student Assignment Tracker" << endl;
    cout << "Course   : Programming Fundamentals" << endl;
    cout << "Language : C++" << endl;
    cout << "File     : " << LOG_FILE << endl;

    cout << "\nConcepts used:" << endl;
    cout << "Variables, conditions, loops, switch case, arrays," << endl;
    cout << "functions, pointers, file handling and login system." << endl;

    cout << "\nTeam Members:" << endl;
    cout << "1. [Your Name Here]" << endl;
    cout << "2. [Team Member 2]" << endl;
    cout << "3. [Team Member 3]" << endl;

    waitForEnter();
}

void displaySessionSummary()
{
    printSeparator('=', 50);
    cout << "\nSession Summary\n" << endl;

    if (totalLogs == 0)
    {
        cout << "No assignments were logged in this session.\n" << endl;
        return;
    }

    double totalTime = 0;

    for (int i = 0; i < totalLogs; i++)
    {
        int h, m, s;
        formatTime(timeSpent[i], &h, &m, &s);

        cout << i + 1 << ". " << assignmentNames[i] << endl;
        cout << "Date: " << logDates[i] << endl;
        cout << "Time: " << h << "h " << m << "m " << s << "s\n" << endl;

        totalTime += timeSpent[i];
    }

    int h, m, s;
    formatTime(totalTime, &h, &m, &s);

    printSeparator('-', 50);
    cout << "Total study time: " << h << "h " << m << "m " << s << "s" << endl;

    if (totalTime < 600)
        cout << "Good start. Keep going!" << endl;
    else if (totalTime < 3600)
        cout << "Good work today." << endl;
    else
        cout << "Great effort. Take some rest too." << endl;
}
