import tkinter as tk
from tkinter import ttk, messagebox
import mysql.connector
from mysql.connector import Error

class EmployeeManagementSystem:
    def __init__(self, root):
        self.root = root
        self.root.title("Employee Management System")
        self.root.geometry("900x600")
        self.root.resizable(False, False)
        
        # Database connection
        self.connect_database()
        
        # Create UI
        self.create_widgets()
        
    def connect_database(self):
        """Connect to MySQL database"""
        self.conn = None
        self.cursor = None
        try:
            self.conn = mysql.connector.connect(
                host='localhost',
                user='root',
                password='',  # Change this to your MySQL password
                database='employee_db'
            )
            self.cursor = self.conn.cursor()
            self.create_table()
        except Error as e:
            messagebox.showwarning("Database Connection", f"Could not connect to database: {e}\n\nThe app will run in demo mode. Please set up MySQL to use full functionality.")
            
    def create_table(self):
        """Create employees table if it doesn't exist"""
        if not self.cursor:
            return
        try:
            self.cursor.execute("""
                CREATE TABLE IF NOT EXISTS employees (
                    id INT AUTO_INCREMENT PRIMARY KEY,
                    name VARCHAR(100) NOT NULL,
                    position VARCHAR(100) NOT NULL,
                    salary DECIMAL(10, 2) NOT NULL,
                    department VARCHAR(100) NOT NULL
                )
            """)
            self.conn.commit()
        except Error as e:
            messagebox.showerror("Database Error", f"Error creating table: {e}")

    def create_widgets(self):
        """Create all UI widgets"""
        # Title
        title_label = tk.Label(self.root, text="Employee Management System", 
                              font=("Arial", 20, "bold"), bg="#2c3e50", fg="white", pady=10)
        title_label.pack(fill=tk.X)
        
        # Input Frame
        input_frame = tk.LabelFrame(self.root, text="Employee Details", 
                                   font=("Arial", 12, "bold"), padx=20, pady=20)
        input_frame.pack(fill=tk.X, padx=20, pady=10)
        
        # Name
        tk.Label(input_frame, text="Name:", font=("Arial", 10)).grid(row=0, column=0, sticky=tk.W, pady=5)
        self.name_entry = tk.Entry(input_frame, font=("Arial", 10), width=30)
        self.name_entry.grid(row=0, column=1, pady=5, padx=10)
        
        # Position
        tk.Label(input_frame, text="Position:", font=("Arial", 10)).grid(row=0, column=2, sticky=tk.W, pady=5)
        self.position_entry = tk.Entry(input_frame, font=("Arial", 10), width=30)
        self.position_entry.grid(row=0, column=3, pady=5, padx=10)
        
        # Salary
        tk.Label(input_frame, text="Salary:", font=("Arial", 10)).grid(row=1, column=0, sticky=tk.W, pady=5)
        self.salary_entry = tk.Entry(input_frame, font=("Arial", 10), width=30)
        self.salary_entry.grid(row=1, column=1, pady=5, padx=10)
        
        # Department
        tk.Label(input_frame, text="Department:", font=("Arial", 10)).grid(row=1, column=2, sticky=tk.W, pady=5)
        self.department_entry = tk.Entry(input_frame, font=("Arial", 10), width=30)
        self.department_entry.grid(row=1, column=3, pady=5, padx=10)
        
        # Buttons Frame
        button_frame = tk.Frame(self.root)
        button_frame.pack(pady=10)
        
        tk.Button(button_frame, text="Add Employee", font=("Arial", 10, "bold"), 
                 bg="#27ae60", fg="white", width=15, command=self.add_employee).grid(row=0, column=0, padx=5)
        tk.Button(button_frame, text="Remove Employee", font=("Arial", 10, "bold"), 
                 bg="#e74c3c", fg="white", width=15, command=self.remove_employee).grid(row=0, column=1, padx=5)
        tk.Button(button_frame, text="Promote Employee", font=("Arial", 10, "bold"), 
                 bg="#3498db", fg="white", width=15, command=self.promote_employee).grid(row=0, column=2, padx=5)
        tk.Button(button_frame, text="Display Employees", font=("Arial", 10, "bold"), 
                 bg="#9b59b6", fg="white", width=15, command=self.display_employees).grid(row=0, column=3, padx=5)
        tk.Button(button_frame, text="Clear Fields", font=("Arial", 10, "bold"), 
                 bg="#95a5a6", fg="white", width=15, command=self.clear_fields).grid(row=0, column=4, padx=5)
        
        # Treeview Frame
        tree_frame = tk.Frame(self.root)
        tree_frame.pack(fill=tk.BOTH, expand=True, padx=20, pady=10)
        
        # Scrollbars
        scroll_y = tk.Scrollbar(tree_frame, orient=tk.VERTICAL)
        scroll_x = tk.Scrollbar(tree_frame, orient=tk.HORIZONTAL)
        
        # Treeview
        self.employee_tree = ttk.Treeview(tree_frame, 
                                         columns=("ID", "Name", "Position", "Salary", "Department"),
                                         yscrollcommand=scroll_y.set, xscrollcommand=scroll_x.set)
        
        scroll_y.pack(side=tk.RIGHT, fill=tk.Y)
        scroll_x.pack(side=tk.BOTTOM, fill=tk.X)
        scroll_y.config(command=self.employee_tree.yview)
        scroll_x.config(command=self.employee_tree.xview)
        
        self.employee_tree.heading("ID", text="ID")
        self.employee_tree.heading("Name", text="Name")
        self.employee_tree.heading("Position", text="Position")
        self.employee_tree.heading("Salary", text="Salary")
        self.employee_tree.heading("Department", text="Department")
        
        self.employee_tree['show'] = 'headings'
        
        self.employee_tree.column("ID", width=50)
        self.employee_tree.column("Name", width=200)
        self.employee_tree.column("Position", width=200)
        self.employee_tree.column("Salary", width=150)
        self.employee_tree.column("Department", width=200)
        
        self.employee_tree.pack(fill=tk.BOTH, expand=True)
        
        # Bind selection event
        self.employee_tree.bind("<ButtonRelease-1>", self.get_selected_row)
        
        # Display employees on startup
        self.display_employees()

    def add_employee(self):
        """Add a new employee to the database"""
        if not self.cursor:
            messagebox.showerror("Database Error", "Not connected to database. Please set up MySQL first.")
            return
            
        if not self.name_entry.get() or not self.position_entry.get() or not self.salary_entry.get() or not self.department_entry.get():
            messagebox.showerror("Error", "All fields are required!")
            return
        
        try:
            salary = float(self.salary_entry.get())
            if salary < 0:
                messagebox.showerror("Error", "Salary must be a positive number!")
                return
                
            query = "INSERT INTO employees (name, position, salary, department) VALUES (%s, %s, %s, %s)"
            values = (self.name_entry.get(), self.position_entry.get(), salary, self.department_entry.get())
            
            self.cursor.execute(query, values)
            self.conn.commit()
            
            messagebox.showinfo("Success", "Employee added successfully!")
            self.clear_fields()
            self.display_employees()
        except ValueError:
            messagebox.showerror("Error", "Salary must be a valid number!")
        except Error as e:
            messagebox.showerror("Database Error", f"Error adding employee: {e}")
    
    def remove_employee(self):
        """Remove selected employee from the database"""
        if not self.cursor:
            messagebox.showerror("Database Error", "Not connected to database. Please set up MySQL first.")
            return
            
        selected = self.employee_tree.selection()
        if not selected:
            messagebox.showerror("Error", "Please select an employee to remove!")
            return
        
        result = messagebox.askyesno("Confirm", "Are you sure you want to remove this employee?")
        if result:
            try:
                item = self.employee_tree.item(selected)
                employee_id = item['values'][0]
                
                query = "DELETE FROM employees WHERE id = %s"
                self.cursor.execute(query, (employee_id,))
                self.conn.commit()
                
                messagebox.showinfo("Success", "Employee removed successfully!")
                self.clear_fields()
                self.display_employees()
            except Error as e:
                messagebox.showerror("Database Error", f"Error removing employee: {e}")
    
    def promote_employee(self):
        """Promote selected employee (update position and salary)"""
        if not self.cursor:
            messagebox.showerror("Database Error", "Not connected to database. Please set up MySQL first.")
            return
            
        selected = self.employee_tree.selection()
        if not selected:
            messagebox.showerror("Error", "Please select an employee to promote!")
            return
        
        if not self.position_entry.get() or not self.salary_entry.get():
            messagebox.showerror("Error", "Please enter new position and salary!")
            return
        
        try:
            salary = float(self.salary_entry.get())
            if salary < 0:
                messagebox.showerror("Error", "Salary must be a positive number!")
                return
            
            item = self.employee_tree.item(selected)
            employee_id = item['values'][0]
            
            query = "UPDATE employees SET position = %s, salary = %s WHERE id = %s"
            values = (self.position_entry.get(), salary, employee_id)
            
            self.cursor.execute(query, values)
            self.conn.commit()
            
            messagebox.showinfo("Success", "Employee promoted successfully!")
            self.clear_fields()
            self.display_employees()
        except ValueError:
            messagebox.showerror("Error", "Salary must be a valid number!")
        except Error as e:
            messagebox.showerror("Database Error", f"Error promoting employee: {e}")
    
    def display_employees(self):
        """Display all employees in the treeview"""
        if not self.cursor:
            return
            
        try:
            # Clear existing data
            for item in self.employee_tree.get_children():
                self.employee_tree.delete(item)
            
            # Fetch and display data
            self.cursor.execute("SELECT * FROM employees")
            rows = self.cursor.fetchall()
            
            for row in rows:
                self.employee_tree.insert("", tk.END, values=row)
        except Error as e:
            messagebox.showerror("Database Error", f"Error displaying employees: {e}")
    
    def get_selected_row(self, event):
        """Get selected row data and populate entry fields"""
        selected = self.employee_tree.selection()
        if selected:
            item = self.employee_tree.item(selected)
            values = item['values']
            
            self.clear_fields()
            self.name_entry.insert(0, values[1])
            self.position_entry.insert(0, values[2])
            self.salary_entry.insert(0, values[3])
            self.department_entry.insert(0, values[4])
    
    def clear_fields(self):
        """Clear all entry fields"""
        self.name_entry.delete(0, tk.END)
        self.position_entry.delete(0, tk.END)
        self.salary_entry.delete(0, tk.END)
        self.department_entry.delete(0, tk.END)
    
    def __del__(self):
        """Close database connection"""
        if hasattr(self, 'conn') and self.conn and self.conn.is_connected():
            self.cursor.close()
            self.conn.close()

if __name__ == "__main__":
    root = tk.Tk()
    app = EmployeeManagementSystem(root)
    root.mainloop()
