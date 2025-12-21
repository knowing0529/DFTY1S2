import tkinter as tk
from tkinter import ttk, messagebox
import json
import os
from datetime import datetime, date
import random

# ----------------------------
# COMPREHENSIVE PET CARE APP
# ----------------------------

class Pet:
    """Class to manage all pet details: appointments, expenses, and feeding logs."""
    def __init__(self, name, species, breed=""):
        self.name = name.strip().capitalize()
        self.species = species.strip().capitalize()
        self.breed = breed.strip().capitalize()
        self.vet_appointments = []
        self.expenses = []
        self.feeding_logs = []
        self.load_all_data()
    
    def load_all_data(self):
        """Loads all data from JSON files for this pet."""
        # Create a safe filename from the pet's name
        safe_name = self.name.replace(" ", "_").lower()
        
        # Load appointments
        if os.path.exists(f"{safe_name}_appointments.json"):
            try:
                with open(f"{safe_name}_appointments.json", "r") as f:
                    self.vet_appointments = json.load(f)
            except (json.JSONDecodeError, FileNotFoundError):
                self.vet_appointments = []
        
        # Load expenses
        if os.path.exists(f"{safe_name}_expenses.json"):
            try:
                with open(f"{safe_name}_expenses.json", "r") as f:
                    self.expenses = json.load(f)
            except (json.JSONDecodeError, FileNotFoundError):
                self.expenses = []
        
        # Load feeding logs
        if os.path.exists(f"{safe_name}_feeding.json"):
            try:
                with open(f"{safe_name}_feeding.json", "r") as f:
                    self.feeding_logs = json.load(f)
            except (json.JSONDecodeError, FileNotFoundError):
                self.feeding_logs = []
    
    # ---------- Appointment Methods ----------
    def add_appointment(self, vet_name, purpose, appointment_date, notes=""):
        appointment = {
            "vet_name": vet_name.strip().capitalize(),
            "purpose": purpose.strip().capitalize(),
            "date": appointment_date,
            "notes": notes.strip(),
            "status": "Scheduled",
            "created_date": str(date.today())
        }
        self.vet_appointments.append(appointment)
        self.save_appointments()
    
    def delete_appointment(self, appointment_index):
        """Delete an appointment by index"""
        if 0 <= appointment_index < len(self.vet_appointments):
            del self.vet_appointments[appointment_index]
            self.save_appointments()
            return True
        return False
    
    def get_upcoming_appointments(self):
        today = date.today()
        upcoming = []
        for apt in self.vet_appointments:
            try:
                apt_date = datetime.strptime(apt["date"], "%Y-%m-%d").date()
                if apt_date >= today and apt.get("status") == "Scheduled":
                    upcoming.append(apt)
            except (ValueError, KeyError):
                continue
        return sorted(upcoming, key=lambda x: x["date"])
    
    def get_past_appointments(self):
        today = date.today()
        past = []
        for apt in self.vet_appointments:
            try:
                apt_date = datetime.strptime(apt["date"], "%Y-%m-%d").date()
                if apt_date < today or apt.get("status") in ["Completed", "Cancelled"]:
                    past.append(apt)
            except (ValueError, KeyError):
                continue
        return sorted(past, key=lambda x: x["date"], reverse=True)
    
    def check_reminders(self):
        today = date.today()
        reminders = []
        for apt in self.vet_appointments:
            if apt.get("status") == "Scheduled":
                try:
                    apt_date = datetime.strptime(apt["date"], "%Y-%m-%d").date()
                    days_until = (apt_date - today).days
                    if 0 <= days_until <= 7:
                        reminders.append((apt, days_until))
                except (ValueError, KeyError):
                    continue
        return reminders
    
    def mark_appointment_completed(self, appointment_index):
        if 0 <= appointment_index < len(self.vet_appointments):
            self.vet_appointments[appointment_index]["status"] = "Completed"
            self.save_appointments()
            return True
        return False
    
    # ---------- Expense Methods ----------
    def add_expense(self, category, amount, description):
        expense = {
            "id": len(self.expenses) + 1,
            "date": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            "category": category.strip(),
            "amount": float(amount),
            "description": description.strip(),
            "pet_name": self.name
        }
        self.expenses.append(expense)
        self.save_expenses()
    
    def delete_expense(self, expense_id):
        for i, exp in enumerate(self.expenses):
            if exp["id"] == expense_id:
                del self.expenses[i]
                # Reassign IDs to maintain sequence
                for j, exp in enumerate(self.expenses, 1):
                    exp["id"] = j
                self.save_expenses()
                return True
        return False
    
    def get_expense_summary(self):
        total = 0
        categories = {}
        for exp in self.expenses:
            try:
                total += exp.get("amount", 0)
                cat = exp.get("category", "Unknown")
                categories[cat] = categories.get(cat, 0) + exp.get("amount", 0)
            except (KeyError, TypeError):
                continue
        return total, categories
    
    # ---------- Feeding Log Methods ----------
    def log_feeding(self, food_type, portion, notes=""):
        feeding = {
            "id": len(self.feeding_logs) + 1,
            "datetime": datetime.now().strftime("%Y-%m-%d %H:%M"),
            "food_type": food_type,
            "portion": portion,
            "notes": notes
        }
        self.feeding_logs.append(feeding)
        self.save_feeding_logs()
        return feeding
    
    def get_recent_feedings(self, count=10):
        return self.feeding_logs[-count:] if self.feeding_logs else []
    
    def delete_feeding(self, feeding_id):
        for i, feeding in enumerate(self.feeding_logs):
            if feeding["id"] == feeding_id:
                del self.feeding_logs[i]
                # Reassign IDs to maintain sequence
                for j, feeding in enumerate(self.feeding_logs, 1):
                    feeding["id"] = j
                self.save_feeding_logs()
                return True
        return False
    
    # ---------- Save Methods ----------
    def save_appointments(self):
        safe_name = self.name.replace(" ", "_").lower()
        try:
            with open(f"{safe_name}_appointments.json", "w") as f:
                json.dump(self.vet_appointments, f, indent=2)
        except Exception as e:
            print(f"Error saving appointments: {e}")
    
    def save_expenses(self):
        safe_name = self.name.replace(" ", "_").lower()
        try:
            with open(f"{safe_name}_expenses.json", "w") as f:
                json.dump(self.expenses, f, indent=2)
        except Exception as e:
            print(f"Error saving expenses: {e}")
    
    def save_feeding_logs(self):
        safe_name = self.name.replace(" ", "_").lower()
        try:
            with open(f"{safe_name}_feeding.json", "w") as f:
                json.dump(self.feeding_logs, f, indent=2)
        except Exception as e:
            print(f"Error saving feeding logs: {e}")


class ComprehensivePetCareApp:
    def __init__(self, master):
        self.master = master
        self.master.title("🏥 Complete Pet Care Manager 🐾")
        self.master.geometry("1000x800")
        self.master.configure(bg='#f8f9fa')
        self.pet = None
        
        # Define Color Palette
        self.COLOR_PRIMARY = '#007bff'      # Blue
        self.COLOR_SECONDARY = '#343a40'    # Dark gray
        self.COLOR_BG = '#f8f9fa'           # Light gray background
        self.COLOR_CONTENT_BG = 'white'     # White content area
        self.COLOR_ACCENT = '#28a745'       # Green for success/completion
        self.COLOR_WARNING = '#ffc107'      # Yellow for warnings
        self.COLOR_DANGER = '#dc3545'       # Red for danger/delete
        self.COLOR_INFO = '#17a2b8'         # Teal for info
        
        self.setup_ui()
    
    def setup_ui(self):
        # Header
        header = tk.Frame(self.master, bg=self.COLOR_PRIMARY, height=80)
        header.pack(fill=tk.X)
        header.pack_propagate(False)
        tk.Label(header, text="🏥 Complete Pet Care Manager", font=("Segoe UI", 24, "bold"), 
                 fg="white", bg=self.COLOR_PRIMARY).pack(pady=10)
        
        # Main container
        main_container = tk.Frame(self.master, bg=self.COLOR_BG)
        main_container.pack(fill=tk.BOTH, expand=True, padx=0, pady=0)
        
        # Sidebar Frame with Canvas for scrolling
        sidebar_container = tk.Frame(main_container, bg=self.COLOR_SECONDARY, width=250)
        sidebar_container.pack(side=tk.LEFT, fill=tk.Y)
        sidebar_container.pack_propagate(False)
        
        # Create Canvas for scrollable sidebar
        canvas = tk.Canvas(sidebar_container, bg=self.COLOR_SECONDARY, highlightthickness=0)
        scrollbar = ttk.Scrollbar(sidebar_container, orient="vertical", command=canvas.yview)
        
        # Scrollable frame inside canvas
        self.sidebar = tk.Frame(canvas, bg=self.COLOR_SECONDARY)
        self.sidebar.bind(
            "<Configure>",
            lambda e: canvas.configure(scrollregion=canvas.bbox("all"))
        )
        
        canvas.create_window((0, 0), window=self.sidebar, anchor="nw", width=250)
        canvas.configure(yscrollcommand=scrollbar.set)
        
        # Pack canvas and scrollbar
        canvas.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
        
        # Navigation buttons (combined all features) - in scrollable frame
        nav_buttons = [
            ("⏎ Register Pet", self.register_pet, self.COLOR_SECONDARY),
            ("📥 Feeding Tracker", self.open_feeding_tracker, self.COLOR_SECONDARY),
            ("💰 Expense Tracker", self.open_expense_tracker, self.COLOR_SECONDARY),
            ("📅 Schedule Visit", self.schedule_appointment, self.COLOR_SECONDARY),
            ("❌ Delete Appointment", self.delete_appointment, self.COLOR_SECONDARY),  
            ("🔔 Reminders", self.check_reminders, self.COLOR_SECONDARY),
            ("📋 All Appointments", self.view_appointments, self.COLOR_SECONDARY),
            ("✅ Mark Completed", self.mark_completed, self.COLOR_SECONDARY),
            ("📊 Quick Stats", self.show_quick_stats, self.COLOR_SECONDARY),
            ("💡 Care Tips", self.show_pet_tips, self.COLOR_SECONDARY),
            ("📈 View Feedings", self.view_feeding_history, self.COLOR_SECONDARY),
            ("🧾 View Expenses", self.view_expenses, self.COLOR_SECONDARY),
            ("❌ Delete Expense", self.delete_expense, self.COLOR_SECONDARY),
            ("❌ Delete Feeding", self.delete_feeding, self.COLOR_SECONDARY),
            ("ℹ️ Pet Info", self.show_pet_info, self.COLOR_SECONDARY)
        ]
        
        for text, command, color in nav_buttons:
            btn = tk.Button(self.sidebar, text=text, command=command, anchor='w',
                            font=("Segoe UI", 11), bg=color, fg='white', 
                            relief='flat', padx=15, pady=10, width=22, borderwidth=0,
                            activebackground=self.COLOR_PRIMARY, activeforeground='white')
            btn.pack(fill=tk.X, padx=0, pady=2)
            btn.bind("<Enter>", lambda e, b=btn: b.config(bg=self.COLOR_PRIMARY))
            btn.bind("<Leave>", lambda e, b=btn: b.config(bg=self.COLOR_SECONDARY))
        
        # Content area
        self.content_frame = tk.Frame(main_container, bg=self.COLOR_CONTENT_BG, relief='flat', bd=0)
        self.content_frame.pack(side=tk.RIGHT, fill=tk.BOTH, expand=True)
        
        # Status bar
        status_bar = tk.Frame(self.master, bg='#dee2e6', height=30)
        status_bar.pack(fill=tk.X, side=tk.BOTTOM)
        status_bar.pack_propagate(False)
        self.status_label = tk.Label(status_bar, text="No pet registered", 
                                     font=("Segoe UI", 10), bg='#dee2e6', fg='#495057')
        self.status_label.pack(side=tk.LEFT, padx=15)
        
        # Enable mouse wheel scrolling for sidebar
        def _on_mousewheel(event):
            canvas.yview_scroll(int(-1*(event.delta/120)), "units")
        
        canvas.bind_all("<MouseWheel>", _on_mousewheel)
        
        self.show_welcome_screen()
    
    def clear_content(self):
        for widget in self.content_frame.winfo_children():
            widget.destroy()
    
    def show_welcome_screen(self):
        self.clear_content()
        tk.Label(self.content_frame, text="WELCOME!", 
                 font=("Segoe UI", 36, "bold"), bg=self.COLOR_CONTENT_BG, fg=self.COLOR_PRIMARY).pack(pady=(100, 10))
        tk.Label(self.content_frame, text="Your comprehensive pet health, feeding, and expense tracker.", 
                 font=("Segoe UI", 14), bg=self.COLOR_CONTENT_BG, fg=self.COLOR_SECONDARY).pack(pady=(0, 50))
        
        if self.pet:
            tk.Label(self.content_frame, text=f"Currently Tracking: {self.pet.name} ({self.pet.species})", 
                     font=("Segoe UI", 16), bg=self.COLOR_CONTENT_BG, fg=self.COLOR_ACCENT).pack(pady=20)
            
            upcoming_count = len(self.pet.get_upcoming_appointments())
            total_expense, _ = self.pet.get_expense_summary()
            feeding_count = len(self.pet.feeding_logs)
            
            tk.Label(self.content_frame, 
                     text=f"📅 Upcoming Visits: {upcoming_count} | 💰 Total Expenses: ${total_expense:.2f} | 🍽️ Feedings: {feeding_count}",
                     font=("Segoe UI", 12), bg=self.COLOR_CONTENT_BG, fg='#6c757d').pack()
        else:
            tk.Button(self.content_frame, text="Get Started: Register Your Pet", command=self.register_pet,
                     font=("Segoe UI", 12, "bold"), bg=self.COLOR_ACCENT, fg='white', 
                     padx=20, pady=10, relief='flat').pack(pady=40)
    
    def create_form(self, title, fields, submit_callback):
        self.clear_content()
        tk.Label(self.content_frame, text=title, font=("Segoe UI", 20, "bold"), 
                 bg=self.COLOR_CONTENT_BG, fg=self.COLOR_PRIMARY).pack(pady=20)
        
        form_frame = tk.Frame(self.content_frame, bg=self.COLOR_CONTENT_BG)
        form_frame.pack(expand=True, fill=tk.X, padx=70, pady=20)
        
        entries = {}
        for field in fields:
            tk.Label(form_frame, text=field["label"], font=("Segoe UI", 11, "bold"), 
                 bg=self.COLOR_CONTENT_BG, fg=self.COLOR_SECONDARY).pack(anchor='w', pady=(10, 2))
            
            if field.get("multiline", False):
                entry = tk.Text(form_frame, font=("Segoe UI", 11), width=40, height=4, bd=1, relief='solid')
                entry.pack(fill=tk.X, pady=(0, 15))
            elif field.get("combo", False):
                entry = ttk.Combobox(form_frame, values=field["values"], font=("Segoe UI", 11), width=38)
                entry.set(field["values"][0] if field["values"] else "")
                entry.pack(fill=tk.X, pady=(0, 15))
            elif field.get("date_dropdown", False):
                # Create dropdowns for date selection
                date_frame = tk.Frame(form_frame, bg=self.COLOR_CONTENT_BG)
                date_frame.pack(fill=tk.X, pady=(0, 15))
                
                # Year dropdown (2024-2030)
                tk.Label(date_frame, text="Year:", font=("Segoe UI", 10), 
                         bg=self.COLOR_CONTENT_BG, fg=self.COLOR_SECONDARY).pack(side=tk.LEFT, padx=(0, 5))
                year_var = tk.StringVar(value=str(date.today().year))
                year_combo = ttk.Combobox(date_frame, textvariable=year_var, 
                                         values=[str(y) for y in range(2024, 2031)], 
                                         width=8, font=("Segoe UI", 10))
                year_combo.pack(side=tk.LEFT, padx=(0, 15))
                
                # Month dropdown
                tk.Label(date_frame, text="Month:", font=("Segoe UI", 10), 
                         bg=self.COLOR_CONTENT_BG, fg=self.COLOR_SECONDARY).pack(side=tk.LEFT, padx=(0, 5))
                month_var = tk.StringVar(value=str(date.today().month).zfill(2))
                month_combo = ttk.Combobox(date_frame, textvariable=month_var, 
                                          values=[str(m).zfill(2) for m in range(1, 13)], 
                                          width=5, font=("Segoe UI", 10))
                month_combo.pack(side=tk.LEFT, padx=(0, 15))
                
                # Day dropdown (will be populated based on month selection)
                tk.Label(date_frame, text="Day:", font=("Segoe UI", 10), 
                         bg=self.COLOR_CONTENT_BG, fg=self.COLOR_SECONDARY).pack(side=tk.LEFT, padx=(0, 5))
                day_var = tk.StringVar(value=str(date.today().day).zfill(2))
                day_combo = ttk.Combobox(date_frame, textvariable=day_var, 
                                        values=[str(d).zfill(2) for d in range(1, 32)], 
                                        width=5, font=("Segoe UI", 10))
                day_combo.pack(side=tk.LEFT)
                
                # Store all variables
                entry = {
                    "year": year_var,
                    "month": month_var,
                    "day": day_var,
                    "year_combo": year_combo,
                    "month_combo": month_combo,
                    "day_combo": day_combo
                }
                
                # Function to update days based on month selection
                def update_days(*args):
                    try:
                        month = int(month_var.get())
                        year = int(year_var.get())
                        
                        # Days in month
                        if month in [1, 3, 5, 7, 8, 10, 12]:
                            days = list(range(1, 32))
                        elif month in [4, 6, 9, 11]:
                            days = list(range(1, 31))
                        else:  # February
                            # Check for leap year
                            if (year % 4 == 0 and year % 100 != 0) or (year % 400 == 0):
                                days = list(range(1, 30))
                            else:
                                days = list(range(1, 29))
                        
                        day_combo['values'] = [str(d).zfill(2) for d in days]
                        
                        # Adjust current day if needed
                        current_day = int(day_var.get())
                        if current_day > len(days):
                            day_var.set(str(days[-1]).zfill(2))
                    except:
                        pass
                
                # Bind update functions
                month_var.trace('w', update_days)
                year_var.trace('w', update_days)
                
                # Initial update
                update_days()
                
            else:
                entry = tk.Entry(form_frame, font=("Segoe UI", 11), width=40, bd=1, relief='solid')
                entry.pack(fill=tk.X, pady=(0, 15))
            
            entries[field["name"]] = entry
        
        tk.Button(form_frame, text=title.split()[0], command=lambda: submit_callback(entries),
                 font=("Segoe UI", 12, "bold"), bg=self.COLOR_PRIMARY, fg='white', 
                 padx=20, pady=10, relief='flat').pack(pady=30)
        
        return entries
    
    def register_pet(self):
        fields = [
            {"name": "name", "label": "Pet Name:"},
            {"name": "species", "label": "Species:"},
            {"name": "breed", "label": "Breed (optional):"}
        ]
        
        def submit(entries):
            name = entries["name"].get().strip()
            species = entries["species"].get().strip()
            breed = entries["breed"].get().strip()
            
            if not name or not species:
                messagebox.showwarning("Missing Info", "Please enter name and species!")
                return
            
            self.pet = Pet(name, species, breed)
            messagebox.showinfo("Welcome!", f"{self.pet.name} registered successfully!")
            self.update_status()
            self.show_welcome_screen()
        
        self.create_form("⏎ Register Your Pet", fields, submit)
    
    # ---------- NEW: Appointment Deletion Method ----------
    def delete_appointment(self):
        """Delete appointment from history"""
        if not self.pet: 
            messagebox.showwarning("No Pet", "Please register a pet first!")
            return
        
        self.clear_content()
        tk.Label(self.content_frame, text="❌ Delete Appointment", 
                 font=("Segoe UI", 20, "bold"), bg=self.COLOR_CONTENT_BG, fg=self.COLOR_DANGER).pack(pady=20)
        
        # Show all appointments including past ones
        all_appointments = sorted(self.pet.vet_appointments, 
                                key=lambda x: datetime.strptime(x.get("date", "1900-01-01"), "%Y-%m-%d"), 
                                reverse=True)
        
        if not all_appointments:
            tk.Label(self.content_frame, text="No appointments to delete.", 
                     font=("Segoe UI", 14), bg=self.COLOR_CONTENT_BG, fg=self.COLOR_SECONDARY).pack(pady=50)
            return
        
        tk.Label(self.content_frame, text="Select appointment to delete:", 
                 font=("Segoe UI", 12, "bold"), bg=self.COLOR_CONTENT_BG, fg=self.COLOR_SECONDARY).pack(pady=10)
        
        # Create a frame for the list
        list_frame = tk.Frame(self.content_frame, bg=self.COLOR_CONTENT_BG)
        list_frame.pack(fill=tk.BOTH, expand=True, padx=50, pady=10)
        
        for idx, apt in enumerate(all_appointments):
            # Determine status color and icon
            status = apt.get("status", "Scheduled")
            if status == "Completed":
                status_icon = "✅"
                bg_color = '#d4edda'  # Light green
                fg_color = '#155724'
            elif status == "Cancelled":
                status_icon = "❌"
                bg_color = '#f8d7da'  # Light red
                fg_color = '#721c24'
            else:
                status_icon = "📅"
                bg_color = '#fff3cd'  # Light yellow
                fg_color = '#856404'
            
            frame = tk.Frame(list_frame, bg=bg_color, relief='solid', bd=1)
            frame.pack(fill=tk.X, pady=3)
            
            # Create info text
            date_str = apt.get('date', 'Unknown')
            purpose = apt.get('purpose', 'Unknown')
            vet_name = apt.get('vet_name', 'Unknown')
            notes = apt.get('notes', '')[:50] + "..." if len(apt.get('notes', '')) > 50 else apt.get('notes', '')
            
            info_text = f"{status_icon} Date: {date_str} | Purpose: {purpose}\n"
            info_text += f"   Vet: {vet_name} | Status: {status}"
            if notes:
                info_text += f"\n   Notes: {notes}"
            
            # Create info label
            info_label = tk.Label(frame, text=info_text, justify=tk.LEFT, 
                                font=("Segoe UI", 9), bg=bg_color, fg=fg_color,
                                padx=10, pady=8, anchor='w')
            info_label.pack(side=tk.LEFT, fill=tk.X, expand=True)
            
            # Delete button with confirmation
            tk.Button(frame, text="Delete", 
                      command=lambda idx=idx, apt_date=date_str, apt_purpose=purpose: 
                      self.confirm_delete_appointment(idx, apt_date, apt_purpose),
                      font=("Segoe UI", 9, "bold"), bg=self.COLOR_DANGER, fg='white', 
                      padx=10, relief='flat').pack(side=tk.RIGHT, padx=10, pady=5)

    def confirm_delete_appointment(self, list_index, apt_date, apt_purpose):
        """Confirm and delete appointment"""
        # Get the actual appointment from the sorted list
        all_appointments = sorted(self.pet.vet_appointments, 
                                key=lambda x: datetime.strptime(x.get("date", "1900-01-01"), "%Y-%m-%d"), 
                                reverse=True)
        
        if list_index >= len(all_appointments):
            messagebox.showerror("Error", "Appointment not found!")
            return
        
        # Find the appointment in the original list
        target_apt = all_appointments[list_index]
        original_index = -1
        
        for i, apt in enumerate(self.pet.vet_appointments):
            if (apt.get('date') == target_apt.get('date') and 
                apt.get('purpose') == target_apt.get('purpose') and
                apt.get('vet_name') == target_apt.get('vet_name')):
                original_index = i
                break
        
        if original_index == -1:
            messagebox.showerror("Error", "Could not find appointment in the list!")
            return
        
        # Confirmation dialog
        if messagebox.askyesno("Confirm Delete", 
                               f"Are you sure you want to delete this appointment?\n\n"
                               f"Date: {apt_date}\n"
                               f"Purpose: {apt_purpose}\n"
                               f"Status: {target_apt.get('status', 'Unknown')}"):
            
            if self.pet.delete_appointment(original_index):
                messagebox.showinfo("Deleted", "Appointment deleted successfully!")
                self.update_status()
                self.delete_appointment()  # Refresh the list
            else:
                messagebox.showerror("Error", "Failed to delete appointment!")

    # ---------- Feeding Tracker Methods ----------
    def open_feeding_tracker(self):
        if not self.pet: 
            messagebox.showwarning("No Pet", "Please register a pet first!")
            return
        
        self.clear_content()
        tk.Label(self.content_frame, text=f"🍽️ Feeding Tracker for {self.pet.name}", 
                 font=("Segoe UI", 20, "bold"), bg=self.COLOR_CONTENT_BG, fg=self.COLOR_PRIMARY).pack(pady=20)
        
        # Main container
        main_frame = tk.Frame(self.content_frame, bg=self.COLOR_CONTENT_BG)
        main_frame.pack(fill=tk.BOTH, expand=True, padx=20, pady=10)
        
        # Left side - Log feeding
        left_frame = tk.LabelFrame(main_frame, text="Log Feeding", font=("Segoe UI", 12, "bold"),
                                  bg=self.COLOR_CONTENT_BG, fg=self.COLOR_PRIMARY, padx=15, pady=15)
        left_frame.pack(side=tk.LEFT, fill=tk.BOTH, expand=True, padx=(0, 10))
        
        tk.Label(left_frame, text="Food Type:", font=("Segoe UI", 11), 
                 bg=self.COLOR_CONTENT_BG, fg=self.COLOR_SECONDARY).pack(anchor='w', pady=(5, 2))
        food_var = tk.StringVar(value="Dry Food")
        food_combo = ttk.Combobox(left_frame, textvariable=food_var, 
                                 values=["Dry Food", "Wet Food", "Treats", "Special Diet", "Other"],
                                 font=("Segoe UI", 11), width=25)
        food_combo.pack(fill=tk.X, pady=(0, 15))
        
        tk.Label(left_frame, text="Portion:", font=("Segoe UI", 11), 
                 bg=self.COLOR_CONTENT_BG, fg=self.COLOR_SECONDARY).pack(anchor='w', pady=(5, 2))
        portion_entry = tk.Entry(left_frame, font=("Segoe UI", 11), width=25)
        portion_entry.pack(fill=tk.X, pady=(0, 15))
        
        tk.Label(left_frame, text="Notes (optional):", font=("Segoe UI", 11), 
                 bg=self.COLOR_CONTENT_BG, fg=self.COLOR_SECONDARY).pack(anchor='w', pady=(5, 2))
        notes_entry = tk.Entry(left_frame, font=("Segoe UI", 11), width=25)
        notes_entry.pack(fill=tk.X, pady=(0, 20))
        
        # Right side - Feeding history
        right_frame = tk.LabelFrame(main_frame, text="Recent Feedings", font=("Segoe UI", 12, "bold"),
                                   bg=self.COLOR_CONTENT_BG, fg=self.COLOR_PRIMARY, padx=15, pady=15)
        right_frame.pack(side=tk.RIGHT, fill=tk.BOTH, expand=True)
        
        # Create treeview
        cols = ("Date/Time", "Food", "Portion", "Notes")
        tree = ttk.Treeview(right_frame, columns=cols, show="headings", height=12)
        
        # Style the treeview
        style = ttk.Style()
        style.theme_use("clam")
        style.configure("Treeview", background="#f8f9fa", fieldbackground="#f8f9fa", 
                       foreground="#495057", font=("Segoe UI", 10))
        style.configure("Treeview.Heading", background=self.COLOR_SECONDARY, 
                       foreground="white", font=("Segoe UI", 10, "bold"))
        
        # Configure columns
        for col in cols:
            tree.heading(col, text=col)
            tree.column(col, width=120, anchor="w")
        
        tree.column("Notes", width=150)
        
        # Add scrollbar
        scrollbar = ttk.Scrollbar(right_frame, orient="vertical", command=tree.yview)
        tree.configure(yscrollcommand=scrollbar.set)
        
        tree.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
        
        def refresh_feeding_tree():
            # Clear existing items
            for item in tree.get_children():
                tree.delete(item)
            
            # Insert data
            for feeding in self.pet.get_recent_feedings(15):
                tree.insert("", tk.END, values=(
                    feeding.get("datetime", ""), 
                    feeding.get("food_type", ""), 
                    feeding.get("portion", ""), 
                    feeding.get("notes", "")[:40] if feeding.get("notes") else ""
                ))
        
        def log_feeding():
            if not portion_entry.get():
                messagebox.showwarning("Error", "Please enter portion amount!")
                return
            
            self.pet.log_feeding(food_var.get(), portion_entry.get(), notes_entry.get())
            messagebox.showinfo("Success", f"Feeding logged for {self.pet.name}!")
            portion_entry.delete(0, tk.END)
            notes_entry.delete(0, tk.END)
            self.update_status()
            # Refresh the feeding tree immediately
            refresh_feeding_tree()
        
        tk.Button(left_frame, text="Log Feeding", command=log_feeding,
                 font=("Segoe UI", 11, "bold"), bg=self.COLOR_ACCENT, fg='white',
                 padx=20, pady=8, relief='flat').pack(pady=10)
        
        # Initial load of feeding data
        refresh_feeding_tree()
        
        # Quick stats
        stats_frame = tk.Frame(self.content_frame, bg=self.COLOR_CONTENT_BG)
        stats_frame.pack(fill=tk.X, padx=20, pady=10)
        
        tk.Label(stats_frame, text=f"Total Feedings Logged: {len(self.pet.feeding_logs)}", 
                font=("Segoe UI", 11, "bold"), bg=self.COLOR_CONTENT_BG, fg=self.COLOR_PRIMARY).pack(side=tk.LEFT, padx=20)
    
    def view_feeding_history(self):
        if not self.pet: 
            messagebox.showwarning("No Pet", "Please register a pet first!")
            return
        
        self.clear_content()
        tk.Label(self.content_frame, text=f"🍽️ Feeding History for {self.pet.name}", 
                 font=("Segoe UI", 20, "bold"), bg=self.COLOR_CONTENT_BG, fg=self.COLOR_PRIMARY).pack(pady=20)
        
        if not self.pet.feeding_logs:
            tk.Label(self.content_frame, text="No feeding logs yet.", 
                     font=("Segoe UI", 14), bg=self.COLOR_CONTENT_BG, fg=self.COLOR_SECONDARY).pack(pady=50)
            return
        
        # Create treeview
        cols = ("ID", "Date/Time", "Food Type", "Portion", "Notes")
        tree = ttk.Treeview(self.content_frame, columns=cols, show="headings", height=20)
        
        # Style the treeview
        style = ttk.Style()
        style.theme_use("clam")
        style.configure("Treeview", background="#f8f9fa", fieldbackground="#f8f9fa", 
                       foreground="#495057", font=("Segoe UI", 10))
        style.configure("Treeview.Heading", background=self.COLOR_SECONDARY, 
                       foreground="white", font=("Segoe UI", 10, "bold"))
        
        # Configure columns
        for col in cols:
            tree.heading(col, text=col)
            tree.column(col, width=100, anchor="center" if col in ["ID", "Portion"] else "w")
        
        tree.column("Date/Time", width=150)
        tree.column("Notes", width=200)
        
        # Add scrollbar
        scrollbar = ttk.Scrollbar(self.content_frame, orient="vertical", command=tree.yview)
        tree.configure(yscrollcommand=scrollbar.set)
        
        tree.pack(side=tk.LEFT, fill=tk.BOTH, expand=True, padx=20, pady=10)
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y, pady=10)
        
        # Insert data in reverse chronological order
        for feeding in reversed(self.pet.feeding_logs):
            tree.insert("", tk.END, values=(
                feeding.get("id", ""), 
                feeding.get("datetime", ""), 
                feeding.get("food_type", ""), 
                feeding.get("portion", ""), 
                feeding.get("notes", "") if feeding.get("notes") else ""
            ))
    
    def delete_feeding(self):
        if not self.pet: 
            messagebox.showwarning("No Pet", "Please register a pet first!")
            return
        
        self.clear_content()
        tk.Label(self.content_frame, text="❌ Delete Feeding", 
                 font=("Segoe UI", 20, "bold"), bg=self.COLOR_CONTENT_BG, fg=self.COLOR_DANGER).pack(pady=20)
        
        # Show current feedings
        if not self.pet.feeding_logs:
            tk.Label(self.content_frame, text="No feedings to delete.", 
                     font=("Segoe UI", 14), bg=self.COLOR_CONTENT_BG, fg=self.COLOR_SECONDARY).pack(pady=50)
            return
        
        tk.Label(self.content_frame, text="Select feeding to delete:", 
                 font=("Segoe UI", 12, "bold"), bg=self.COLOR_CONTENT_BG, fg=self.COLOR_SECONDARY).pack(pady=10)
        
        # Create a frame for the list
        list_frame = tk.Frame(self.content_frame, bg=self.COLOR_CONTENT_BG)
        list_frame.pack(fill=tk.BOTH, expand=True, padx=50, pady=10)
        
        for feeding in self.pet.feeding_logs:
            frame = tk.Frame(list_frame, bg='#f8d7da', relief='flat', bd=1)
            frame.pack(fill=tk.X, pady=2)
            
            info = f"ID: {feeding.get('id', '')} | {feeding.get('datetime', '')} | {feeding.get('food_type', '')}: {feeding.get('portion', '')}"
            tk.Label(frame, text=info, font=("Segoe UI", 10), bg='#f8d7da', fg='#721c24', padx=10, pady=5).pack(side=tk.LEFT)
            
            tk.Button(frame, text="Delete", command=lambda fid=feeding.get('id', 0): self.confirm_delete_feeding(fid),
                      font=("Segoe UI", 9, "bold"), bg=self.COLOR_DANGER, fg='white', padx=10, relief='flat').pack(side=tk.RIGHT, padx=10)
    
    def confirm_delete_feeding(self, feeding_id):
        if messagebox.askyesno("Confirm Delete", "Are you sure you want to delete this feeding record?"):
            if self.pet.delete_feeding(feeding_id):
                messagebox.showinfo("Deleted", "Feeding record deleted successfully!")
                self.update_status()
                self.delete_feeding()  # Refresh the list
    
    # ---------- Expense Tracker Methods ----------
    def open_expense_tracker(self):
        if not self.pet: 
            messagebox.showwarning("No Pet", "Please register a pet first!")
            return
        
        self.clear_content()
        tk.Label(self.content_frame, text=f"💰 Expense Tracker for {self.pet.name}", 
                 font=("Segoe UI", 20, "bold"), bg=self.COLOR_CONTENT_BG, fg=self.COLOR_PRIMARY).pack(pady=20)
        
        # Main container
        main_frame = tk.Frame(self.content_frame, bg=self.COLOR_CONTENT_BG)
        main_frame.pack(fill=tk.BOTH, expand=True, padx=20, pady=10)
        
        # Left side - Add expense
        left_frame = tk.LabelFrame(main_frame, text="Add Expense", font=("Segoe UI", 12, "bold"),
                                  bg=self.COLOR_CONTENT_BG, fg=self.COLOR_PRIMARY, padx=15, pady=15)
        left_frame.pack(side=tk.LEFT, fill=tk.BOTH, expand=True, padx=(0, 10))
        
        tk.Label(left_frame, text="Category:", font=("Segoe UI", 11), 
                 bg=self.COLOR_CONTENT_BG, fg=self.COLOR_SECONDARY).pack(anchor='w', pady=(5, 2))
        
        cat_combo = ttk.Combobox(left_frame, 
                                values=["Food", "Vet", "Grooming", "Toys", "Medication", "Insurance", "Other"],
                                font=("Segoe UI", 11), width=25)
        cat_combo.set("Food")
        cat_combo.pack(fill=tk.X, pady=(0, 15))
        
        tk.Label(left_frame, text="Amount ($):", font=("Segoe UI", 11), 
                 bg=self.COLOR_CONTENT_BG, fg=self.COLOR_SECONDARY).pack(anchor='w', pady=(5, 2))
        amt_entry = tk.Entry(left_frame, font=("Segoe UI", 11), width=25)
        amt_entry.pack(fill=tk.X, pady=(0, 15))
        
        tk.Label(left_frame, text="Description:", font=("Segoe UI", 11), 
                 bg=self.COLOR_CONTENT_BG, fg=self.COLOR_SECONDARY).pack(anchor='w', pady=(5, 2))
        desc_entry = tk.Entry(left_frame, font=("Segoe UI", 11), width=25)
        desc_entry.pack(fill=tk.X, pady=(0, 20))
        
        # Right side - Expense summary and recent
        right_frame = tk.Frame(main_frame, bg=self.COLOR_CONTENT_BG)
        right_frame.pack(side=tk.RIGHT, fill=tk.BOTH, expand=True)
        
        # Summary frame
        summary_frame = tk.LabelFrame(right_frame, text="Expense Summary", font=("Segoe UI", 12, "bold"),
                                     bg=self.COLOR_CONTENT_BG, fg=self.COLOR_PRIMARY, padx=15, pady=15)
        summary_frame.pack(fill=tk.X, pady=(0, 10))
        
        # Recent expenses
        recent_frame = tk.LabelFrame(right_frame, text="Recent Expenses", font=("Segoe UI", 12, "bold"),
                                    bg=self.COLOR_CONTENT_BG, fg=self.COLOR_PRIMARY, padx=15, pady=15)
        recent_frame.pack(fill=tk.BOTH, expand=True)
        
        # Create treeview for recent expenses
        cols = ("Date", "Category", "Amount", "Description")
        tree = ttk.Treeview(recent_frame, columns=cols, show="headings", height=8)
        
        style = ttk.Style()
        style.theme_use("clam")
        style.configure("Treeview", background="#f8f9fa", fieldbackground="#f8f9fa", 
                       foreground="#495057", font=("Segoe UI", 10))
        style.configure("Treeview.Heading", background=self.COLOR_SECONDARY, 
                       foreground="white", font=("Segoe UI", 10, "bold"))
        
        for col in cols:
            tree.heading(col, text=col)
            tree.column(col, width=100, anchor="center" if col == "Amount" else "w")
        
        tree.column("Description", width=150)
        
        scrollbar = ttk.Scrollbar(recent_frame, orient="vertical", command=tree.yview)
        tree.configure(yscrollcommand=scrollbar.set)
        
        tree.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
        
        def refresh_expense_tree():
            # Clear existing items
            for item in tree.get_children():
                tree.delete(item)
            
            # Insert recent expenses
            recent_expenses = self.pet.expenses[-10:] if self.pet.expenses else []
            for exp in recent_expenses:
                tree.insert("", tk.END, values=(
                    exp.get("date", "")[:10], 
                    exp.get("category", ""), 
                    f"${exp.get('amount', 0):.2f}", 
                    exp.get("description", "")[:30] if exp.get("description") else ""
                ))
            
            # Update summary
            total, categories = self.pet.get_expense_summary()
            # Clear summary frame
            for widget in summary_frame.winfo_children():
                widget.destroy()
            
            tk.Label(summary_frame, text=f"Total Expenses: ${total:.2f}", 
                    font=("Segoe UI", 14, "bold"), bg=self.COLOR_CONTENT_BG, fg=self.COLOR_ACCENT).pack(anchor='w')
            
            # Show top categories if any
            if categories:
                tk.Label(summary_frame, text="Top Categories:", 
                        font=("Segoe UI", 11, "bold"), bg=self.COLOR_CONTENT_BG, fg=self.COLOR_SECONDARY).pack(anchor='w', pady=(5, 0))
                for cat, amount in list(categories.items())[:3]:  # Show top 3
                    tk.Label(summary_frame, text=f"  {cat}: ${amount:.2f}", 
                            font=("Segoe UI", 10), bg=self.COLOR_CONTENT_BG, fg=self.COLOR_SECONDARY).pack(anchor='w')
        
        def add_expense():
            category = cat_combo.get().strip()
            amount = amt_entry.get().strip()
            description = desc_entry.get().strip()
            
            if not category or not amount:
                messagebox.showwarning("Missing Info", "Please fill all required fields!")
                return
            
            try:
                float_amount = float(amount)
                if float_amount <= 0:
                    raise ValueError
            except ValueError:
                messagebox.showerror("Invalid Amount", "Please enter a valid positive number!")
                return
            
            self.pet.add_expense(category, amount, description)
            messagebox.showinfo("Success!", f"Expense of ${float_amount:.2f} added for {self.pet.name}!")
            amt_entry.delete(0, tk.END)
            desc_entry.delete(0, tk.END)
            self.update_status()
            # Refresh the expense list and summary immediately
            refresh_expense_tree()
        
        tk.Button(left_frame, text="Add Expense", command=add_expense,
                 font=("Segoe UI", 11, "bold"), bg=self.COLOR_ACCENT, fg='white',
                 padx=20, pady=8, relief='flat').pack(pady=10)
        
        # Initial load of expense data
        refresh_expense_tree()
    
    # ---------- Appointment Methods ----------
    def schedule_appointment(self):
        if not self.pet: 
            messagebox.showwarning("No Pet", "Please register a pet first!")
            return
        
        self.clear_content()
        tk.Label(self.content_frame, text=f"📅 Schedule Appointment for {self.pet.name}", 
                 font=("Segoe UI", 20, "bold"), bg=self.COLOR_CONTENT_BG, fg=self.COLOR_PRIMARY).pack(pady=20)
        
        # Create form with dropdown date selection
        form_frame = tk.Frame(self.content_frame, bg=self.COLOR_CONTENT_BG)
        form_frame.pack(expand=True, fill=tk.X, padx=70, pady=20)
        
        tk.Label(form_frame, text="Vet Clinic/Doctor:", font=("Segoe UI", 11, "bold"), 
                 bg=self.COLOR_CONTENT_BG, fg=self.COLOR_SECONDARY).pack(anchor='w', pady=(10, 2))
        vet_entry = tk.Entry(form_frame, font=("Segoe UI", 11), width=40, bd=1, relief='solid')
        vet_entry.pack(fill=tk.X, pady=(0, 15))
        
        tk.Label(form_frame, text="Purpose:", font=("Segoe UI", 11, "bold"), 
                 bg=self.COLOR_CONTENT_BG, fg=self.COLOR_SECONDARY).pack(anchor='w', pady=(10, 2))
        purpose_entry = tk.Entry(form_frame, font=("Segoe UI", 11), width=40, bd=1, relief='solid')
        purpose_entry.pack(fill=tk.X, pady=(0, 15))
        
        tk.Label(form_frame, text="Appointment Date:", font=("Segoe UI", 11, "bold"), 
                 bg=self.COLOR_CONTENT_BG, fg=self.COLOR_SECONDARY).pack(anchor='w', pady=(10, 2))
        
        # Date selection using dropdowns
        date_frame = tk.Frame(form_frame, bg=self.COLOR_CONTENT_BG)
        date_frame.pack(fill=tk.X, pady=(0, 15))
        
        # Year dropdown (2024-2030)
        tk.Label(date_frame, text="Year:", font=("Segoe UI", 10), 
                 bg=self.COLOR_CONTENT_BG, fg=self.COLOR_SECONDARY).pack(side=tk.LEFT, padx=(0, 5))
        year_var = tk.StringVar(value=str(date.today().year))
        year_combo = ttk.Combobox(date_frame, textvariable=year_var, 
                                 values=[str(y) for y in range(2024, 2031)], 
                                 width=8, font=("Segoe UI", 10))
        year_combo.pack(side=tk.LEFT, padx=(0, 15))
        
        # Month dropdown
        tk.Label(date_frame, text="Month:", font=("Segoe UI", 10), 
                 bg=self.COLOR_CONTENT_BG, fg=self.COLOR_SECONDARY).pack(side=tk.LEFT, padx=(0, 5))
        month_var = tk.StringVar(value=str(date.today().month).zfill(2))
        month_combo = ttk.Combobox(date_frame, textvariable=month_var, 
                                  values=[str(m).zfill(2) for m in range(1, 13)], 
                                  width=5, font=("Segoe UI", 10))
        month_combo.pack(side=tk.LEFT, padx=(0, 15))
        
        # Day dropdown (will be populated based on month selection)
        tk.Label(date_frame, text="Day:", font=("Segoe UI", 10), 
                 bg=self.COLOR_CONTENT_BG, fg=self.COLOR_SECONDARY).pack(side=tk.LEFT, padx=(0, 5))
        day_var = tk.StringVar(value=str(date.today().day).zfill(2))
        day_combo = ttk.Combobox(date_frame, textvariable=day_var, 
                                values=[str(d).zfill(2) for d in range(1, 32)], 
                                width=5, font=("Segoe UI", 10))
        day_combo.pack(side=tk.LEFT)
        
        # Function to update days based on month selection
        def update_days(*args):
            try:
                month = int(month_var.get())
                year = int(year_var.get())
                
                # Days in month
                if month in [1, 3, 5, 7, 8, 10, 12]:
                    days = list(range(1, 32))
                elif month in [4, 6, 9, 11]:
                    days = list(range(1, 31))
                else:  # February
                    # Check for leap year
                    if (year % 4 == 0 and year % 100 != 0) or (year % 400 == 0):
                        days = list(range(1, 30))
                    else:
                        days = list(range(1, 29))
                
                day_combo['values'] = [str(d).zfill(2) for d in days]
                
                # Adjust current day if needed
                current_day = int(day_var.get())
                if current_day > len(days):
                    day_var.set(str(days[-1]).zfill(2))
            except:
                pass
        
        # Bind update functions
        month_var.trace('w', update_days)
        year_var.trace('w', update_days)
        
        # Initial update
        update_days()
        
        tk.Label(form_frame, text="Notes (optional):", font=("Segoe UI", 11, "bold"), 
                 bg=self.COLOR_CONTENT_BG, fg=self.COLOR_SECONDARY).pack(anchor='w', pady=(10, 2))
        notes_text = tk.Text(form_frame, font=("Segoe UI", 11), width=40, height=4, bd=1, relief='solid')
        notes_text.pack(fill=tk.X, pady=(0, 15))
        
        def submit():
            vet = vet_entry.get().strip()
            purpose = purpose_entry.get().strip()
            
            # Get date from dropdowns
            year = year_var.get().strip()
            month = month_var.get().strip()
            day = day_var.get().strip()
            
            if not all([vet, purpose, year, month, day]):
                messagebox.showwarning("Missing Info", "Please fill all required fields!")
                return
            
            # Format date as YYYY-MM-DD
            date_val = f"{year}-{month}-{day}"
            
            # Validate date
            try:
                datetime.strptime(date_val, "%Y-%m-%d")
            except ValueError:
                messagebox.showerror("Invalid Date", "Please select a valid date!")
                return
            
            notes = notes_text.get("1.0", tk.END).strip()
            
            self.pet.add_appointment(vet, purpose, date_val, notes)
            messagebox.showinfo("Scheduled!", f"Appointment scheduled for {self.pet.name} on {date_val}!")
            self.update_status()
            self.show_welcome_screen()
        
        tk.Button(form_frame, text="Schedule Appointment", command=submit,
                 font=("Segoe UI", 12, "bold"), bg=self.COLOR_PRIMARY, fg='white', 
                 padx=20, pady=10, relief='flat').pack(pady=30)
    
    def check_reminders(self):
        if not self.pet: 
            messagebox.showwarning("No Pet", "Please register a pet first!")
            return
        
        self.clear_content()
        tk.Label(self.content_frame, text="🔔 Upcoming Reminders", font=("Segoe UI", 20, "bold"), 
                 bg=self.COLOR_CONTENT_BG, fg=self.COLOR_PRIMARY).pack(pady=20)
        
        reminders = self.pet.check_reminders()
        if not reminders:
            tk.Label(self.content_frame, text="🎉 All Clear! No appointments in the next 7 days.", 
                     font=("Segoe UI", 14), bg=self.COLOR_CONTENT_BG, fg=self.COLOR_ACCENT).pack(pady=50)
            return
        
        list_frame = tk.Frame(self.content_frame, bg=self.COLOR_CONTENT_BG)
        list_frame.pack(fill=tk.BOTH, expand=True, padx=30, pady=10)
        
        for apt, days in reminders:
            days_text = "*TODAY!" if days == 0 else f"in **{days} days*"
            reminder_text = f"📅 *{apt['date']}* - {days_text}\n🏥 {apt['purpose']} with {apt['vet_name']}"
            
            reminder_label = tk.Label(list_frame, text=reminder_text, justify=tk.LEFT, 
                                      font=("Segoe UI", 11), bg='#fff3cd', fg='#856404', 
                                      padx=15, pady=10, relief='solid', bd=1, anchor='w')
            reminder_label.pack(fill=tk.X, pady=5)
    
    def view_appointments(self):
        if not self.pet: 
            messagebox.showwarning("No Pet", "Please register a pet first!")
            return
        
        self.clear_content()
        tk.Label(self.content_frame, text=f"📋 Appointment History for {self.pet.name}", 
                 font=("Segoe UI", 20, "bold"), bg=self.COLOR_CONTENT_BG, fg=self.COLOR_PRIMARY).pack(pady=20)
        
        scrolled_text = tk.Text(self.content_frame, wrap=tk.WORD, padx=15, pady=15, 
                                font=("Segoe UI", 10), bg='#f8f9fa', relief='flat', bd=1)
        scrolled_text.pack(fill=tk.BOTH, expand=True, padx=30, pady=10)
        
        appointments = sorted(self.pet.vet_appointments, 
                              key=lambda x: datetime.strptime(x.get("date", "1900-01-01"), "%Y-%m-%d"), 
                              reverse=True)
        
        if not appointments:
            scrolled_text.insert(tk.END, "No appointments found.")
        else:
            for apt in appointments:
                status = apt.get("status", "Scheduled")
                
                if status == "Completed":
                    status_icon = "✅"
                    color_tag = "completed"
                elif status == "Cancelled":
                    status_icon = "❌"
                    color_tag = "cancelled"
                else:
                    status_icon = "📅"
                    color_tag = "scheduled"

                scrolled_text.insert(tk.END, f"{status_icon} ", color_tag)
                scrolled_text.insert(tk.END, f"{apt.get('date', 'Unknown')} - {apt.get('purpose', 'Unknown')} ({status})\n", color_tag)
                scrolled_text.insert(tk.END, f"  Vet: {apt.get('vet_name', 'Unknown')}\n", 'detail')
                scrolled_text.insert(tk.END, f"  Notes: {apt.get('notes', 'None') or 'None'}\n\n", 'detail')
        
        scrolled_text.tag_config("completed", foreground="#28a745", font=("Segoe UI", 10, "bold"))
        scrolled_text.tag_config("scheduled", foreground="#007bff", font=("Segoe UI", 10, "bold"))
        scrolled_text.tag_config("cancelled", foreground="#dc3545", font=("Segoe UI", 10, "bold"))
        scrolled_text.tag_config("detail", foreground="#495057", font=("Segoe UI", 9))

        scrolled_text.config(state=tk.DISABLED)
    
    def view_expenses(self):
        if not self.pet: 
            messagebox.showwarning("No Pet", "Please register a pet first!")
            return
        
        self.clear_content()
        tk.Label(self.content_frame, text=f"💰 Expense History for {self.pet.name}", 
                 font=("Segoe UI", 20, "bold"), bg=self.COLOR_CONTENT_BG, fg=self.COLOR_PRIMARY).pack(pady=20)
        
        # Create treeview
        cols = ("ID", "Date", "Category", "Amount", "Description")
        tree = ttk.Treeview(self.content_frame, columns=cols, show="headings", height=15)
        
        # Style the treeview
        style = ttk.Style()
        style.theme_use("clam")
        style.configure("Treeview", background="#f8f9fa", fieldbackground="#f8f9fa", foreground="#495057")
        style.configure("Treeview.Heading", background=self.COLOR_SECONDARY, foreground="white", font=("Segoe UI", 10, "bold"))
        
        # Configure columns
        for col in cols:
            tree.heading(col, text=col)
            tree.column(col, width=100, anchor="center" if col in ["ID", "Amount"] else "w")
        
        tree.column("Description", width=200)
        
        # Add scrollbar
        scrollbar = ttk.Scrollbar(self.content_frame, orient="vertical", command=tree.yview)
        tree.configure(yscrollcommand=scrollbar.set)
        
        tree.pack(side=tk.LEFT, fill=tk.BOTH, expand=True, padx=20, pady=10)
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y, pady=10)
        
        # Insert data
        for exp in self.pet.expenses:
            tree.insert("", tk.END, values=(
                exp.get("id", ""), exp.get("date", ""), exp.get("category", ""),
                f"${exp.get('amount', 0):.2f}", exp.get("description", "")
            ))
    
    def delete_expense(self):
        if not self.pet: 
            messagebox.showwarning("No Pet", "Please register a pet first!")
            return
        
        self.clear_content()
        tk.Label(self.content_frame, text="❌ Delete Expense", 
                 font=("Segoe UI", 20, "bold"), bg=self.COLOR_CONTENT_BG, fg=self.COLOR_DANGER).pack(pady=20)
        
        # Show current expenses
        if not self.pet.expenses:
            tk.Label(self.content_frame, text="No expenses to delete.", 
                     font=("Segoe UI", 14), bg=self.COLOR_CONTENT_BG, fg=self.COLOR_SECONDARY).pack(pady=50)
            return
        
        tk.Label(self.content_frame, text="Select expense to delete:", 
                 font=("Segoe UI", 12, "bold"), bg=self.COLOR_CONTENT_BG, fg=self.COLOR_SECONDARY).pack(pady=10)
        
        # Create a frame for the list
        list_frame = tk.Frame(self.content_frame, bg=self.COLOR_CONTENT_BG)
        list_frame.pack(fill=tk.BOTH, expand=True, padx=50, pady=10)
        
        for exp in self.pet.expenses:
            frame = tk.Frame(list_frame, bg='#f8d7da', relief='flat', bd=1)
            frame.pack(fill=tk.X, pady=2)
            
            info = f"ID: {exp.get('id', '')} | {exp.get('date', '')} | {exp.get('category', '')}: ${exp.get('amount', 0):.2f}"
            tk.Label(frame, text=info, font=("Segoe UI", 10), bg='#f8d7da', fg='#721c24', padx=10, pady=5).pack(side=tk.LEFT)
            
            tk.Button(frame, text="Delete", command=lambda eid=exp.get('id', 0): self.confirm_delete_expense(eid),
                      font=("Segoe UI", 9, "bold"), bg=self.COLOR_DANGER, fg='white', padx=10, relief='flat').pack(side=tk.RIGHT, padx=10)
    
    def confirm_delete_expense(self, expense_id):
        if messagebox.askyesno("Confirm Delete", "Are you sure you want to delete this expense?"):
            if self.pet.delete_expense(expense_id):
                messagebox.showinfo("Deleted", "Expense deleted successfully!")
                self.update_status()
                self.delete_expense()  # Refresh the list
    
    def mark_completed(self):
        if not self.pet: 
            messagebox.showwarning("No Pet", "Please register a pet first!")
            return
        
        self.clear_content()
        tk.Label(self.content_frame, text="✅ Mark Appointment Complete", 
                 font=("Segoe UI", 20, "bold"), bg=self.COLOR_CONTENT_BG, fg=self.COLOR_PRIMARY).pack(pady=20)
        
        upcoming = self.pet.get_upcoming_appointments()
        if not upcoming:
            tk.Label(self.content_frame, text="🎉 All scheduled appointments completed!", 
                     font=("Segoe UI", 14), bg=self.COLOR_CONTENT_BG, fg=self.COLOR_ACCENT).pack(pady=50)
            return
        
        for i, apt in enumerate(upcoming):
            frame = tk.Frame(self.content_frame, bg='#e9ecef', relief='flat', bd=1)
            frame.pack(fill=tk.X, padx=30, pady=5)
            
            info = f"📅 *{apt.get('date', 'Unknown')}* - {apt.get('purpose', 'Unknown')} with *{apt.get('vet_name', 'Unknown')}*"
            tk.Label(frame, text=info, font=("Segoe UI", 10), bg='#e9ecef', padx=10, pady=8).pack(side=tk.LEFT)
            
            tk.Button(frame, text="Complete", command=lambda idx=i: self.complete_appointment(idx),
                      font=("Segoe UI", 9, "bold"), bg=self.COLOR_ACCENT, fg='white', padx=10, relief='flat').pack(side=tk.RIGHT, padx=10)
    
    def complete_appointment(self, index):
        upcoming = self.pet.get_upcoming_appointments()
        if 0 <= index < len(upcoming):
            # Find the original index in the full appointments list
            try:
                original_index = next(i for i, apt in enumerate(self.pet.vet_appointments) 
                                     if apt.get("date") == upcoming[index].get("date") 
                                     and apt.get("purpose") == upcoming[index].get("purpose"))
                self.pet.mark_appointment_completed(original_index)
                messagebox.showinfo("Completed!", f"Appointment on {upcoming[index].get('date', 'Unknown')} marked complete!")
                self.update_status()
                self.mark_completed()
            except StopIteration:
                messagebox.showerror("Error", "Could not find appointment in the list.")
    
    # ---------- Additional Features ----------
    def show_pet_tips(self):
        self.clear_content()
        tk.Label(self.content_frame, text="💡 Pet Care Tips", font=("Segoe UI", 20, "bold"), 
                 bg=self.COLOR_CONTENT_BG, fg=self.COLOR_PRIMARY).pack(pady=20)
        
        tips = [
            "🐕 Regular vet check-ups keep your pet healthy! Don't skip annual visits.",
            "💉 Timely vaccinations and parasite control are essential for prevention.",
            "🍖 A balanced, high-quality diet tailored to their life stage is key.",
            "💧 Ensure fresh, clean water is available at all times.",
            "🚶‍♂ Daily physical and mental exercise prevents boredom and obesity.",
            "🦷 Good dental hygiene is vital. Consider brushing or dental treats.",
            "🧠 Socialization and affection keep your pet mentally happy.",
            "💰 Track expenses to budget effectively for your pet's needs.",
            "🍽️ Consistent feeding times help establish a routine for your pet.",
            "⚖️ Monitor your pet's weight and adjust food portions accordingly."
        ]
        
        tip = random.choice(tips)
        
        tip_frame = tk.Frame(self.content_frame, bg='#eaf5ff', padx=20, pady=20, relief='solid', bd=1)
        tip_frame.pack(expand=True, padx=50, pady=50)

        tk.Label(tip_frame, text="Pet Wellness Tip:", font=("Segoe UI", 14, "bold"), 
                 bg='#eaf5ff', fg=self.COLOR_PRIMARY).pack(pady=(0, 10))
                 
        tk.Label(tip_frame, text=tip, font=("Segoe UI", 12), 
                 bg='#eaf5ff', fg=self.COLOR_SECONDARY, wraplength=450, justify=tk.CENTER).pack()
                 
        tk.Button(self.content_frame, text="Get Another Tip", command=self.show_pet_tips,
                  font=("Segoe UI", 10), bg=self.COLOR_PRIMARY, fg='white', 
                  padx=15, pady=5, relief='flat').pack(pady=10)
    
    def show_pet_info(self):
        if not self.pet:
            messagebox.showwarning("No Pet", "Please register a pet first!")
            return
        
        self.clear_content()
        tk.Label(self.content_frame, text=f"ℹ️ Pet Information: {self.pet.name}", 
                 font=("Segoe UI", 20, "bold"), bg=self.COLOR_CONTENT_BG, fg=self.COLOR_PRIMARY).pack(pady=20)
        
        info_frame = tk.Frame(self.content_frame, bg=self.COLOR_CONTENT_BG)
        info_frame.pack(expand=True, padx=50, pady=30)
        
        # Pet details
        tk.Label(info_frame, text=f"Name: {self.pet.name}", 
                 font=("Segoe UI", 14, "bold"), bg=self.COLOR_CONTENT_BG, 
                 fg=self.COLOR_SECONDARY).pack(anchor='w', pady=10)
        
        tk.Label(info_frame, text=f"Species: {self.pet.species}", 
                 font=("Segoe UI", 12), bg=self.COLOR_CONTENT_BG, 
                 fg=self.COLOR_SECONDARY).pack(anchor='w', pady=5)
        
        if self.pet.breed:
            tk.Label(info_frame, text=f"Breed: {self.pet.breed}", 
                     font=("Segoe UI", 12), bg=self.COLOR_CONTENT_BG, 
                     fg=self.COLOR_SECONDARY).pack(anchor='w', pady=5)
        
        # Statistics
        stats_frame = tk.Frame(info_frame, bg='#e9ecef', relief='solid', bd=1, padx=20, pady=20)
        stats_frame.pack(fill=tk.X, pady=20)
        
        tk.Label(stats_frame, text="📊 Statistics", 
                 font=("Segoe UI", 14, "bold"), bg='#e9ecef', 
                 fg=self.COLOR_PRIMARY).pack(anchor='w', pady=(0, 10))
        
        # Calculate stats
        total_expense, categories = self.pet.get_expense_summary()
        upcoming_count = len(self.pet.get_upcoming_appointments())
        total_appointments = len(self.pet.vet_appointments)
        feeding_count = len(self.pet.feeding_logs)
        
        stats = [
            f"🍽️ Total Feedings: {feeding_count}",
            f"💰 Total Expenses: ${total_expense:.2f}",
            f"📅 Total Appointments: {total_appointments}",
            f"🔔 Upcoming Appointments: {upcoming_count}",
            f"📈 Expense Categories: {len(categories)}"
        ]
        
        for stat in stats:
            tk.Label(stats_frame, text=stat, font=("Segoe UI", 11), 
                     bg='#e9ecef', fg=self.COLOR_SECONDARY).pack(anchor='w', pady=2)
    
    def show_quick_stats(self):
        if not self.pet: 
            messagebox.showwarning("No Stats", "Please register a pet first!")
            return
        
        self.clear_content()
        tk.Label(self.content_frame, text=f"📊 Quick Stats for {self.pet.name}", 
                 font=("Segoe UI", 20, "bold"), bg=self.COLOR_CONTENT_BG, fg=self.COLOR_PRIMARY).pack(pady=20)
        
        # Appointment stats
        upcoming = len(self.pet.get_upcoming_appointments())
        past = len(self.pet.get_past_appointments())
        completed_past = len([apt for apt in self.pet.vet_appointments if apt.get("status") == "Completed"])
        total_appointments = len(self.pet.vet_appointments)
        
        # Expense stats
        total_ex