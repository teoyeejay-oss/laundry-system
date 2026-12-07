# Laundry Service Assistant System

## 1. Project Overview

The **Laundry Service Assistant System** is a Python-based desktop application developed to help manage the daily operations of a laundry service business.

The system provides a graphical user interface (GUI) that allows users to manage customer information, create and maintain laundry orders, track order status, calculate payments, and view business reports.

The application is developed using Python and the Tkinter library. It consists of five main modules that work together using shared data files to maintain consistent records across the system.

## 2. Main Features

The system consists of the following five modules:

### Module 1: Customer Management
- Register new customers and store their information.
- View and search existing customer records.
- Update customer details.
- Delete customer records.
- Manage customer membership information.

### Module 2: Laundry Order Management
- Create new laundry orders.
- View and search existing orders.
- Update order information.
- Delete laundry orders.
- Record customer ID, laundry weight, selected services, order date and order status.
- Validate order information before saving.

### Module 3: Laundry Service Tracking
- View existing laundry orders.
- Search for specific orders.
- Check the current status of laundry orders.
- Retrieve order information from the shared order records.

### Module 4: Payment Calculator
- Calculate laundry service charges based on weight and selected services.
- Apply a 5% membership discount for eligible members.
- Calculate 6% service tax after the membership discount.
- Display the payment breakdown and final amount.
- Allow users to edit eligible pending orders before payment.
- Save successful payment records.
- Update the order status to Completed after successful payment.
- Generate and display payment receipts.
- Prevent duplicate payments for the same order.

### Module 5: Main Menu and Reporting
- Provide a central dashboard to access all system modules.
- Display the total number of registered customers and members.
- Generate business summaries, including total orders, pending orders, completed orders and recorded revenue.
- Display an order status overview and recent payment history.

## 3. Technologies Used

- **Programming Language:** Python
- **GUI Framework:** Tkinter
- **Data Storage:** Text files and JSON files
- **Python Modules:** os, sys, subprocess, json, datetime and tkinter

## 4. Data Storage

The system uses local files to store and share information between modules.

| File | Purpose |
|---|---|
| `customers.txt` | Stores registered customer information. |
| `members.txt` | Stores membership information. |
| `orders.json` | Stores laundry order details and order status. |
| `payment_records.json` | Stores successful payment records. |

These files allow the system to retain records between program executions.

## 5. How to Run the Application

1. Make sure Python is installed on your computer.
2. Download or clone the project files.
3. Place the Python source file and its related data files in the same project folder.
4. Open a terminal in the project folder.
5. Run the following command:

```bash
python "Laundry_Service_system_v15 (1).py"
```

6. The main dashboard will appear.
7. Select the required module from the sidebar to access its functions.

**Note:** The system uses Tkinter for its graphical interface. Make sure your Python environment supports Tkinter.

## 6. System Workflow

The system follows a connected workflow:

1. Register customer information through Customer Management.
2. Create a laundry order through Laundry Order Management.
3. Track the order through Laundry Service Tracking.
4. Calculate and process payment through the Payment Calculator.
5. View business statistics and payment history through Summary and Reporting.

The modules share data files to ensure that customer, order and payment information can be accessed by the relevant parts of the system.

## 7. Project Objective

The main objective of this project is to develop a simple and user-friendly laundry service management application that helps reduce manual record-keeping and improves the efficiency of daily laundry business operations.
