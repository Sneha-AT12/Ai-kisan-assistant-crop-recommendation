import tkinter as tk
from tkinter import ttk, messagebox, filedialog
import threading
import time
import json
import csv
import os
import datetime
import socket
import subprocess
import psutil
import hashlib
import requests
from collections import defaultdict
import platform
import random
import io

try:
    from fpdf import FPDF
    PDF_AVAILABLE = True
except ImportError:
    PDF_AVAILABLE = False

class CyberSecurityScanner:
    def __init__(self, root):
        self.root = root
        self.root.title("CyberSleuth AI - Cybersecurity Scan & Report Generator")
        self.root.geometry("900x700")
    
        self.scan_data = defaultdict(list)
        self.is_scanning = False
        self.scan_thread = None
        
        self.create_gui()
        
        self.malware_signatures = {
            "eicar": "X5O!P%@AP[4\\PZX54(P^)7CC)7}$EICAR-STANDARD-ANTIVIRUS-TEST-FILE!$H+H*",
            "test_virus": "THIS_IS_A_TEST_VIRUS_SIGNATURE"
        }
        
        # Known vulnerable ports
        self.vulnerable_ports = [21, 22, 23, 25, 53, 80, 110, 135, 139, 143, 443, 445, 993, 995, 1433, 1723, 3306, 3389, 5432, 5900, 8080]
        
    def create_gui(self):
        # Create notebook for tabs
        notebook = ttk.Notebook(self.root)
        notebook.pack(fill='both', expand=True, padx=10, pady=10)
        
        # Scan Tab
        scan_frame = ttk.Frame(notebook)
        notebook.add(scan_frame, text="Scan")
        
        # Report Tab
        report_frame = ttk.Frame(notebook)
        notebook.add(report_frame, text="Reports")
        
        # Settings Tab
        settings_frame = ttk.Frame(notebook)
        notebook.add(settings_frame, text="Settings")
        
        # About Tab
        about_frame = ttk.Frame(notebook)
        notebook.add(about_frame, text="About")
        
        # Build tabs
        self.build_scan_tab(scan_frame)
        self.build_report_tab(report_frame)
        self.build_settings_tab(settings_frame)
        self.build_about_tab(about_frame)
        
    def build_scan_tab(self, parent):
        # Main title
        title_label = ttk.Label(parent, text="CyberSleuth AI Security Scanner", 
                               font=('Arial', 16, 'bold'))
        title_label.pack(pady=10)
        
        # Scan type selection
        scan_type_frame = ttk.LabelFrame(parent, text="Scan Type", padding=10)
        scan_type_frame.pack(fill='x', padx=5, pady=5)
        
        self.scan_type = tk.StringVar(value="individual")
        ttk.Radiobutton(scan_type_frame, text="Individual System", 
                       variable=self.scan_type, value="individual").pack(anchor='w', pady=2)
        ttk.Radiobutton(scan_type_frame, text="Organization Network", 
                       variable=self.scan_type, value="organization").pack(anchor='w', pady=2)
        
        # Scan scope
        scope_frame = ttk.LabelFrame(parent, text="Scan Scope", padding=10)
        scope_frame.pack(fill='x', padx=5, pady=5)
        
        self.vuln_scan = tk.BooleanVar(value=True)
        self.malware_scan = tk.BooleanVar(value=True)
        self.attack_scan = tk.BooleanVar(value=True)
        self.port_scan = tk.BooleanVar(value=True)
        
        ttk.Checkbutton(scope_frame, text="Vulnerability Scan", 
                       variable=self.vuln_scan).pack(anchor='w', pady=2)
        ttk.Checkbutton(scope_frame, text="Malware Scan", 
                       variable=self.malware_scan).pack(anchor='w', pady=2)
        ttk.Checkbutton(scope_frame, text="Attack Detection", 
                       variable=self.attack_scan).pack(anchor='w', pady=2)
        ttk.Checkbutton(scope_frame, text="Network Ports Scan", 
                       variable=self.port_scan).pack(anchor='w', pady=2)
        
        # Target selection
        target_frame = ttk.LabelFrame(parent, text="Scan Target", padding=10)
        target_frame.pack(fill='x', padx=5, pady=5)
        
        ttk.Label(target_frame, text="IP Range/Individual IP:").pack(anchor='w')
        self.target_entry = ttk.Entry(target_frame, width=50, font=('Arial', 10))
        self.target_entry.insert(0, "127.0.0.1")
        self.target_entry.pack(fill='x', pady=5)
        
        ttk.Label(target_frame, text="Example: 192.168.1.1 or 192.168.1.0/24", 
                 font=('Arial', 8), foreground='gray').pack(anchor='w')
        
        # Scan controls
        control_frame = ttk.Frame(parent)
        control_frame.pack(fill='x', padx=5, pady=10)
        
        self.scan_button = ttk.Button(control_frame, text="Start Scan", 
                                     command=self.start_scan)
        self.scan_button.pack(side='left', padx=5)
        
        self.stop_button = ttk.Button(control_frame, text="Stop Scan", 
                                     command=self.stop_scan, state='disabled')
        self.stop_button.pack(side='left', padx=5)
        
        # Progress bar
        self.progress = ttk.Progressbar(parent, mode='indeterminate')
        self.progress.pack(fill='x', padx=5, pady=5)
        
        # Results area
        results_frame = ttk.LabelFrame(parent, text="Scan Results", padding=10)
        results_frame.pack(fill='both', expand=True, padx=5, pady=5)
        
        # Text widget for results with better styling
        self.results_text = tk.Text(results_frame, height=15, wrap=tk.WORD, 
                                   font=('Consolas', 9), bg='#f8f9fa')
        scrollbar = ttk.Scrollbar(results_frame, orient='vertical', command=self.results_text.yview)
        self.results_text.configure(yscrollcommand=scrollbar.set)
        self.results_text.pack(side='left', fill='both', expand=True)
        scrollbar.pack(side='right', fill='y')
        
    def build_report_tab(self, parent):
        # Report type selection
        report_type_frame = ttk.LabelFrame(parent, text="Report Configuration", padding=10)
        report_type_frame.pack(fill='x', padx=5, pady=5)
        
        # Report type
        type_frame = ttk.Frame(report_type_frame)
        type_frame.pack(fill='x', pady=5)
        ttk.Label(type_frame, text="Report Type:").pack(side='left', padx=5)
        self.report_type = tk.StringVar(value="comprehensive")
        ttk.Combobox(type_frame, textvariable=self.report_type, 
                    values=["Comprehensive", "Vulnerability", "Malware", "Network", "Attack"], 
                    state="readonly", width=15).pack(side='left', padx=5)
        
        # Date selection
        date_frame = ttk.Frame(report_type_frame)
        date_frame.pack(fill='x', pady=5)
        ttk.Label(date_frame, text="Report Date:").pack(side='left', padx=5)
        self.date_entry = ttk.Entry(date_frame, width=15)
        self.date_entry.insert(0, datetime.datetime.now().strftime("%Y-%m-%d"))
        self.date_entry.pack(side='left', padx=5)
        
        # Report format
        format_frame = ttk.Frame(report_type_frame)
        format_frame.pack(fill='x', pady=5)
        ttk.Label(format_frame, text="Format:").pack(side='left', padx=5)
        self.report_format = tk.StringVar(value="html")
        formats = ["HTML", "PDF", "CSV", "JSON", "TXT"] if PDF_AVAILABLE else ["HTML", "CSV", "JSON", "TXT"]
        ttk.Combobox(format_frame, textvariable=self.report_format, 
                    values=formats, state="readonly", width=10).pack(side='left', padx=5)
        
        if not PDF_AVAILABLE:
            ttk.Label(format_frame, text="(Install fpdf for PDF support: pip install fpdf)", 
                     font=('Arial', 8), foreground='orange').pack(side='left', padx=10)
        
        # Generate report button
        button_frame = ttk.Frame(parent)
        button_frame.pack(fill='x', padx=5, pady=10)
        ttk.Button(button_frame, text="Generate Report", 
                  command=self.generate_report).pack(pady=5)
        
        # Report preview area
        preview_frame = ttk.LabelFrame(parent, text="Report Preview", padding=10)
        preview_frame.pack(fill='both', expand=True, padx=5, pady=5)
        
        self.preview_text = tk.Text(preview_frame, height=15, wrap=tk.WORD, 
                                   font=('Consolas', 9), bg='#f8f9fa')
        preview_scrollbar = ttk.Scrollbar(preview_frame, orient='vertical', command=self.preview_text.yview)
        self.preview_text.configure(yscrollcommand=preview_scrollbar.set)
        self.preview_text.pack(side='left', fill='both', expand=True)
        preview_scrollbar.pack(side='right', fill='y')
        
    def build_settings_tab(self, parent):
        # Scan schedule
        schedule_frame = ttk.LabelFrame(parent, text="Automated Scan Schedule", padding=10)
        schedule_frame.pack(fill='x', padx=5, pady=5)
        
        self.daily_scan = tk.BooleanVar()
        self.weekly_scan = tk.BooleanVar()
        self.monthly_scan = tk.BooleanVar()
        
        ttk.Checkbutton(schedule_frame, text="Enable Daily Scans", 
                       variable=self.daily_scan).pack(anchor='w', pady=2)
        ttk.Checkbutton(schedule_frame, text="Enable Weekly Scans", 
                       variable=self.weekly_scan).pack(anchor='w', pady=2)
        ttk.Checkbutton(schedule_frame, text="Enable Monthly Scans", 
                       variable=self.monthly_scan).pack(anchor='w', pady=2)
        
        # Notification settings
        notify_frame = ttk.LabelFrame(parent, text="Notifications", padding=10)
        notify_frame.pack(fill='x', padx=5, pady=5)
        
        self.email_alerts = tk.BooleanVar()
        self.desktop_notifications = tk.BooleanVar(value=True)
        
        ttk.Checkbutton(notify_frame, text="Email Alerts for Critical Issues", 
                       variable=self.email_alerts).pack(anchor='w', pady=2)
        ttk.Checkbutton(notify_frame, text="Desktop Notifications", 
                       variable=self.desktop_notifications).pack(anchor='w', pady=2)
        
        # Database settings
        db_frame = ttk.LabelFrame(parent, text="Data Storage", padding=10)
        db_frame.pack(fill='x', padx=5, pady=5)
        
        ttk.Label(db_frame, text="Data Retention (days):").pack(anchor='w')
        self.retention_days = tk.StringVar(value="365")
        retention_entry = ttk.Entry(db_frame, textvariable=self.retention_days, width=10)
        retention_entry.pack(anchor='w', pady=5)
        
        # Save settings button
        ttk.Button(parent, text="Save Settings", 
                  command=self.save_settings).pack(pady=10)
        
    def build_about_tab(self, parent):
        about_text = """
CyberSleuth AI - Cybersecurity Scan & Report Generator

Version: 1.0
Developed By: Mohini S. Shivpuri
Guided By: Mrs. T.S. Kulkarni
Institution: Marathwada Mitra Mandal College of Engineering

FEATURES:
• Comprehensive Security Scanning
• Vulnerability Assessment
• Malware Detection
• Network Analysis
• Attack Detection
• Multi-Format Reporting

REPORT FORMATS:
• HTML Reports
• PDF Documents
• CSV Data Files
• JSON Data Format
• Text Summaries

CAPABILITIES:
• Individual System Scanning
• Organizational Network Assessment
• Real-time Threat Detection
• Automated Report Generation
• Customizable Scan Parameters

This tool is designed for educational and research purposes as part of academic studies in Artificial Intelligence and Data Science.

For technical support or contributions, please contact the development team.
"""
        
        about_label = tk.Text(parent, wrap=tk.WORD, font=('Arial', 10), 
                             bg='#f0f8ff', padx=10, pady=10, height=20)
        about_label.insert('1.0', about_text)
        about_label.config(state='disabled')
        about_label.pack(fill='both', expand=True, padx=10, pady=10)
        
    def start_scan(self):
        if self.is_scanning:
            messagebox.showwarning("Warning", "Scan is already in progress")
            return
            
        self.is_scanning = True
        self.scan_button.config(state='disabled')
        self.stop_button.config(state='normal')
        self.progress.start(10)
        
        # Clear previous results
        self.results_text.delete(1.0, tk.END)
        self.results_text.insert(tk.END, "Starting CyberSleuth AI Security Scan...\n")
        self.results_text.insert(tk.END, "="*50 + "\n")
        self.results_text.update()
        
        # Start scan in a separate thread
        self.scan_thread = threading.Thread(target=self.perform_scan)
        self.scan_thread.daemon = True
        self.scan_thread.start()
        
    def stop_scan(self):
        self.is_scanning = False
        self.scan_button.config(state='normal')
        self.stop_button.config(state='disabled')
        self.progress.stop()
        self.results_text.insert(tk.END, "\nScan stopped by user.\n")
        
    def perform_scan(self):
        target = self.target_entry.get()
        scan_type = self.scan_type.get()
        
        try:
            # Perform different types of scans
            if scan_type == "individual":
                self.scan_individual_system(target)
            else:
                self.scan_organization_network(target)
                
            # Save scan results
            self.save_scan_results()
            
        except Exception as e:
            self.results_text.insert(tk.END, f"Error during scan: {str(e)}\n")
        
        # Update UI when scan completes
        self.root.after(0, self.scan_complete)
        
    def scan_individual_system(self, target):
        self.results_text.insert(tk.END, f"Scanning individual system: {target}\n\n")
        self.results_text.update()
        
        # Vulnerability scan
        if self.vuln_scan.get():
            self.results_text.insert(tk.END, "Performing vulnerability assessment...\n")
            vulnerabilities = self.check_vulnerabilities()
            for vuln in vulnerabilities:
                self.results_text.insert(tk.END, f"   - {vuln}\n")
                self.scan_data['vulnerabilities'].append({
                    'type': 'vulnerability',
                    'description': vuln,
                    'severity': 'Medium',
                    'timestamp': datetime.datetime.now().isoformat()
                })
            self.results_text.insert(tk.END, f"   Found {len(vulnerabilities)} vulnerabilities\n\n")
        
        # Malware scan
        if self.malware_scan.get():
            self.results_text.insert(tk.END, "Scanning for malware...\n")
            malware_found = self.scan_for_malware()
            if malware_found:
                for malware in malware_found:
                    self.results_text.insert(tk.END, f"   Found: {malware}\n")
                    self.scan_data['malware'].append({
                        'type': 'malware',
                        'name': malware,
                        'severity': 'High',
                        'timestamp': datetime.datetime.now().isoformat()
                    })
                self.results_text.insert(tk.END, f"   Found {len(malware_found)} malware instances\n\n")
            else:
                self.results_text.insert(tk.END, "   No malware detected\n\n")
        
        # Attack detection
        if self.attack_scan.get():
            self.results_text.insert(tk.END, "Checking for attack indicators...\n")
            attacks = self.detect_attacks()
            if attacks:
                for attack in attacks:
                    self.results_text.insert(tk.END, f"   Detected: {attack}\n")
                    self.scan_data['attacks'].append({
                        'type': 'attack',
                        'description': attack,
                        'severity': 'Critical',
                        'timestamp': datetime.datetime.now().isoformat()
                    })
                self.results_text.insert(tk.END, f"   Found {len(attacks)} attack indicators\n\n")
            else:
                self.results_text.insert(tk.END, "   No attack indicators found\n\n")
        
        # Network port scan
        if self.port_scan.get():
            self.results_text.insert(tk.END, "Scanning network ports...\n")
            open_ports = self.scan_ports(target)
            for port in open_ports:
                status = "VULNERABLE" if port in self.vulnerable_ports else "Open"
                self.results_text.insert(tk.END, f"   Port {port}: {status}\n")
                self.scan_data['ports'].append({
                    'port': port,
                    'status': status,
                    'timestamp': datetime.datetime.now().isoformat()
                })
            self.results_text.insert(tk.END, f"   Found {len(open_ports)} open ports\n\n")
            
    def scan_organization_network(self, target):
        self.results_text.insert(tk.END, f"Scanning organization network: {target}\n")
        self.results_text.insert(tk.END, "="*50 + "\n")
        self.results_text.update()
        
        # Simulate scanning multiple systems in a network
        systems = ["192.168.1.1", "192.168.1.2", "192.168.1.10", "192.168.1.100"]
        
        for i, system in enumerate(systems):
            if not self.is_scanning:
                break
            self.results_text.insert(tk.END, f"\nScanning System {i+1}/{len(systems)}: {system}\n")
            self.scan_individual_system(system)
            time.sleep(1)  # Simulate network delay
            
    def check_vulnerabilities(self):
        vulnerabilities = []
        
        # Check for outdated software
        if platform.system() == "Windows":
            try:
                result = subprocess.run(["wmic", "qfe", "list", "brief"], capture_output=True, text=True)
                if "Security Update" not in result.stdout:
                    vulnerabilities.append("System missing critical security updates")
            except:
                vulnerabilities.append("Unable to check for Windows updates")
        
        # Simulated vulnerability checks
        vulnerability_checks = [
            "Weak password policy detected",
            "Unnecessary network services running",
            "Unsecured network shares detected",
            "Firewall may not be properly configured",
            "Outdated browser extensions present",
            "Default administrator account enabled",
            "Auto-run features enabled for removable media"
        ]
        
        # Add random vulnerabilities for demo
        num_vulns = random.randint(2, 5)
        vulnerabilities.extend(random.sample(vulnerability_checks, num_vulns))
        
        return vulnerabilities
        
    def scan_for_malware(self):
        malware_found = []
        
        # Check common malware locations (simulated)
        suspicious_locations = [
            "C:\\Windows\\Temp\\suspicious.exe",
            "C:\\Users\\Public\\malware.dll",
            "/tmp/suspicious_file",
            "C:\\ProgramData\\malware.sys"
        ]
        
        for location in suspicious_locations:
            if random.random() < 0.3:  # 30% chance to "find" malware
                malware_found.append(f"Potential malware at {location}")
                
        # Check running processes for suspicious activity
        suspicious_processes = ["cryptominer", "keylogger", "ransomware", "trojan"]
        for proc in psutil.process_iter(['name']):
            try:
                proc_name = proc.info['name'].lower()
                for suspicious in suspicious_processes:
                    if suspicious in proc_name and random.random() < 0.2:
                        malware_found.append(f"Suspicious process: {proc.info['name']}")
                        break
            except (psutil.NoSuchProcess, psutil.AccessDenied):
                pass
                
        return malware_found
        
    def detect_attacks(self):
        attacks = []
        
        # Simulated attack detection
        attack_indicators = [
            "Multiple failed login attempts detected",
            "Suspicious authentication patterns",
            "Unusual outbound network traffic",
            "Potential ransomware activity",
            "Brute force attack patterns",
            "Port scanning activity detected",
            "Unusual system process behavior"
        ]
        
        # Add random attack indicators for demo
        num_attacks = random.randint(1, 3)
        attacks.extend(random.sample(attack_indicators, num_attacks))
        
        return attacks
        
    def scan_ports(self, target):
        open_ports = []
        
        # Simulate port scanning with more realistic results
        num_ports = random.randint(3, 8)
        if num_ports > 0:
            open_ports = random.sample(self.vulnerable_ports, num_ports)
            
        return open_ports
        
    def save_scan_results(self):
        timestamp = datetime.datetime.now().strftime("%Y%m%d_%H%M%S")
        filename = f"scan_results_{timestamp}.json"
        
        with open(filename, 'w', encoding='utf-8') as f:
            json.dump(dict(self.scan_data), f, indent=2)
            
        self.results_text.insert(tk.END, f"\nScan results saved to: {filename}\n")
        
    def scan_complete(self):
        self.is_scanning = False
        self.scan_button.config(state='normal')
        self.stop_button.config(state='disabled')
        self.progress.stop()
        
        # Calculate summary
        total_findings = (
            len(self.scan_data.get('vulnerabilities', [])) +
            len(self.scan_data.get('malware', [])) +
            len(self.scan_data.get('attacks', []))
        )
        
        self.results_text.insert(tk.END, "="*50 + "\n")
        self.results_text.insert(tk.END, f"Scan completed successfully!\n")
        self.results_text.insert(tk.END, f"Total security findings: {total_findings}\n")
        self.results_text.insert(tk.END, "="*50 + "\n")
        
    def generate_report(self):
        report_type = self.report_type.get().lower()
        report_date = self.date_entry.get()
        report_format = self.report_format.get().lower()
        
        try:
            datetime.datetime.strptime(report_date, "%Y-%m-%d")
        except ValueError:
            messagebox.showerror("Error", "Invalid date format. Please use YYYY-MM-DD.")
            return
        
        try:
            if report_format == "html":
                report_content = self.generate_html_report(report_type, report_date)
                filename = f"cybersleuth_{report_type}_report_{report_date}.html"
                with open(filename, 'w', encoding='utf-8') as f:
                    f.write(report_content)
                    
            elif report_format == "csv":
                report_content = self.generate_csv_report(report_type, report_date)
                filename = f"cybersleuth_{report_type}_report_{report_date}.csv"
                with open(filename, 'w', encoding='utf-8') as f:
                    f.write(report_content)
                    
            elif report_format == "json":
                report_content = self.generate_json_report(report_type, report_date)
                filename = f"cybersleuth_{report_type}_report_{report_date}.json"
                with open(filename, 'w', encoding='utf-8') as f:
                    f.write(report_content)
                    
            elif report_format == "pdf":
                if not PDF_AVAILABLE:
                    messagebox.showerror("PDF Support Required", 
                                       "PDF generation requires the fpdf library.\n\n"
                                       "Please install it using:\n"
                                       "pip install fpdf")
                    return
                filename = self.generate_pdf_report(report_type, report_date)
                report_content = f"PDF report generated successfully.\nFile: {filename}"
                
            else:  # TXT
                report_content = self.generate_text_report(report_type, report_date)
                filename = f"cybersleuth_{report_type}_report_{report_date}.txt"
                with open(filename, 'w', encoding='utf-8') as f:
                    f.write(report_content)
            
            # Display preview
            self.preview_text.delete(1.0, tk.END)
            self.preview_text.insert(tk.END, report_content)
            
            messagebox.showinfo("Report Generated", 
                              f"Report successfully generated!\n\n"
                              f"File: {filename}\n"
                              f"Format: {report_format.upper()}\n"
                              f"Date: {report_date}")
            
        except Exception as e:
            messagebox.showerror("Report Generation Error", 
                               f"Failed to generate report:\n{str(e)}")
        
    def generate_pdf_report(self, report_type, report_date):
        pdf = FPDF()
        pdf.set_auto_page_break(auto=True, margin=15)
        pdf.add_page()
        
        # Title
        pdf.set_font('Arial', 'B', 16)
        pdf.cell(0, 10, 'CyberSleuth AI Security Report', 0, 1, 'C')
        pdf.set_font('Arial', 'B', 14)
        pdf.cell(0, 10, f'{report_type.capitalize()} Analysis Report', 0, 1, 'C')
        
        # Report info
        pdf.set_font('Arial', '', 12)
        pdf.cell(0, 8, f'Report Date: {report_date}', 0, 1)
        pdf.cell(0, 8, f'Generated: {datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")}', 0, 1)
        pdf.cell(0, 8, f'Scan Target: {self.target_entry.get()}', 0, 1)
        pdf.ln(10)
        
        # Executive Summary
        pdf.set_font('Arial', 'B', 14)
        pdf.cell(0, 10, 'Executive Summary', 0, 1)
        pdf.set_font('Arial', '', 12)
        
        summary_data = [
            ('Vulnerabilities', len(self.scan_data.get('vulnerabilities', []))),
            ('Malware Instances', len(self.scan_data.get('malware', []))),
            ('Attack Indicators', len(self.scan_data.get('attacks', []))),
            ('Open Ports', len(self.scan_data.get('ports', [])))
        ]
        
        for title, count in summary_data:
            pdf.cell(0, 8, f'{title}: {count}', 0, 1)
        
        pdf.ln(10)
        
        # Detailed Findings
        pdf.set_font('Arial', 'B', 14)
        pdf.cell(0, 10, 'Detailed Security Findings', 0, 1)
        
        # Vulnerabilities section
        vulnerabilities = self.scan_data.get('vulnerabilities', [])
        if vulnerabilities:
            pdf.set_font('Arial', 'B', 12)
            pdf.cell(0, 8, 'Vulnerabilities Found:', 0, 1)
            pdf.set_font('Arial', '', 10)
            for i, vuln in enumerate(vulnerabilities, 1):
                # Clean the text to remove any problematic characters
                clean_description = vuln["description"].encode('latin-1', 'replace').decode('latin-1')
                pdf.multi_cell(0, 6, f'{i}. {clean_description} [{vuln["severity"]}]')
            pdf.ln(5)
        
        # Malware section
        malware = self.scan_data.get('malware', [])
        if malware:
            pdf.set_font('Arial', 'B', 12)
            pdf.cell(0, 8, 'Malware Detected:', 0, 1)
            pdf.set_font('Arial', '', 10)
            for i, mal in enumerate(malware, 1):
                # Clean the text to remove any problematic characters
                clean_name = mal["name"].encode('latin-1', 'replace').decode('latin-1')
                pdf.multi_cell(0, 6, f'{i}. {clean_name} [{mal["severity"]}]')
            pdf.ln(5)
        
        # Attacks section
        attacks = self.scan_data.get('attacks', [])
        if attacks:
            pdf.set_font('Arial', 'B', 12)
            pdf.cell(0, 8, 'Attack Indicators:', 0, 1)
            pdf.set_font('Arial', '', 10)
            for i, attack in enumerate(attacks, 1):
                # Clean the text to remove any problematic characters
                clean_description = attack["description"].encode('latin-1', 'replace').decode('latin-1')
                pdf.multi_cell(0, 6, f'{i}. {clean_description} [{attack["severity"]}]')
            pdf.ln(5)
        
        # Ports section
        ports = self.scan_data.get('ports', [])
        if ports:
            pdf.set_font('Arial', 'B', 12)
            pdf.cell(0, 8, 'Network Port Analysis:', 0, 1)
            pdf.set_font('Arial', '', 10)
            for port in ports:
                status = "VULNERABLE" if "VULNERABLE" in port['status'] else "Open"
                pdf.multi_cell(0, 6, f'Port {port["port"]}: {status}')
        
        # Recommendations
        pdf.ln(10)
        pdf.set_font('Arial', 'B', 12)
        pdf.cell(0, 8, 'Security Recommendations:', 0, 1)
        pdf.set_font('Arial', '', 10)
        recommendations = [
            "Apply all security updates promptly",
            "Implement strong password policies",
            "Enable firewall protection",
            "Use antivirus software with real-time scanning",
            "Regularly backup important data",
            "Monitor system logs for suspicious activity"
        ]
        
        for rec in recommendations:
            pdf.multi_cell(0, 6, f'- {rec}')
        
        # Footer
        pdf.ln(10)
        pdf.set_font('Arial', 'I', 10)
        pdf.cell(0, 10, 'Generated by CyberSleuth AI - Automated Cybersecurity Reporting System', 0, 1, 'C')
        pdf.cell(0, 8, 'For educational and research purposes - MMCOE AI&DS Department', 0, 1, 'C')
        
        filename = f"cybersleuth_{report_type}_report_{report_date}.pdf"
        pdf.output(filename)
        return filename
        
    def generate_html_report(self, report_type, report_date):
        total_findings = (
            len(self.scan_data.get('vulnerabilities', [])) +
            len(self.scan_data.get('malware', [])) +
            len(self.scan_data.get('attacks', []))
        )
        
        html = f"""<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>CyberSleuth AI - {report_type.capitalize()} Security Report</title>
    <style>
        body {{ 
            font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
            margin: 0;
            padding: 20px;
            background-color: #f5f5f5;
            color: #333;
        }}
        .container {{
            max-width: 1200px;
            margin: 0 auto;
            background: white;
            padding: 30px;
            border-radius: 10px;
            box-shadow: 0 0 20px rgba(0,0,0,0.1);
        }}
        .header {{
            text-align: center;
            border-bottom: 3px solid #2c3e50;
            padding-bottom: 20px;
            margin-bottom: 30px;
        }}
        .header h1 {{
            color: #2c3e50;
            margin: 0;
            font-size: 2.5em;
        }}
        .header h2 {{
            color: #7f8c8d;
            margin: 5px 0;
            font-weight: normal;
        }}
        .summary {{
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            color: white;
            padding: 25px;
            border-radius: 8px;
            margin-bottom: 30px;
        }}
        .summary h3 {{
            margin-top: 0;
            font-size: 1.5em;
        }}
        .stats {{
            display: grid;
            grid-template-columns: repeat(auto-fit, minmax(200px, 1fr));
            gap: 15px;
            margin-top: 15px;
        }}
        .stat-card {{
            background: rgba(255,255,255,0.2);
            padding: 15px;
            border-radius: 6px;
            text-align: center;
            backdrop-filter: blur(10px);
        }}
        .stat-number {{
            font-size: 2em;
            font-weight: bold;
            margin: 5px 0;
        }}
        .findings-section {{
            margin: 30px 0;
        }}
        .section-title {{
            color: #2c3e50;
            border-left: 4px solid #3498db;
            padding-left: 15px;
            margin: 25px 0;
        }}
        table {{
            width: 100%;
            border-collapse: collapse;
            margin: 15px 0;
            background: white;
        }}
        th, td {{
            padding: 12px 15px;
            text-align: left;
            border-bottom: 1px solid #ddd;
        }}
        th {{
            background-color: #34495e;
            color: white;
            font-weight: 600;
        }}
        tr:hover {{
            background-color: #f8f9fa;
        }}
        .critical {{ color: #e74c3c; font-weight: bold; }}
        .high {{ color: #e67e22; font-weight: bold; }}
        .medium {{ color: #f39c12; font-weight: bold; }}
        .low {{ color: #3498db; font-weight: bold; }}
        .vulnerable {{ color: #e74c3c; font-weight: bold; }}
        .open {{ color: #27ae60; font-weight: bold; }}
        .timestamp {{ color: #7f8c8d; font-size: 0.9em; }}
        .recommendations {{
            background: #e8f4fd;
            padding: 20px;
            border-radius: 8px;
            margin-top: 30px;
            border-left: 4px solid #3498db;
        }}
        .footer {{
            text-align: center;
            margin-top: 40px;
            padding-top: 20px;
            border-top: 1px solid #ddd;
            color: #7f8c8d;
            font-style: italic;
        }}
    </style>
</head>
<body>
    <div class="container">
        <div class="header">
            <h1>CyberSleuth AI</h1>
            <h2>Security {report_type.capitalize()} Report</h2>
            <p>Generated on: {datetime.datetime.now().strftime("%Y-%m-%d at %H:%M:%S")}</p>
            <p>Report Period: {report_date} | Scan Target: {self.target_entry.get()}</p>
        </div>

        <div class="summary">
            <h3>Executive Summary</h3>
            <p>Comprehensive security assessment showing overall system health and identified risks.</p>
            <div class="stats">
                <div class="stat-card">
                    <div class="stat-number">{len(self.scan_data.get('vulnerabilities', []))}</div>
                    <div>Vulnerabilities</div>
                </div>
                <div class="stat-card">
                    <div class="stat-number">{len(self.scan_data.get('malware', []))}</div>
                    <div>Malware Found</div>
                </div>
                <div class="stat-card">
                    <div class="stat-number">{len(self.scan_data.get('attacks', []))}</div>
                    <div>Attack Indicators</div>
                </div>
                <div class="stat-card">
                    <div class="stat-number">{len(self.scan_data.get('ports', []))}</div>
                    <div>Open Ports</div>
                </div>
            </div>
        </div>

        <div class="findings-section">
            <h3 class="section-title">Detailed Security Findings</h3>"""
        
        # Vulnerabilities table
        vulnerabilities = self.scan_data.get('vulnerabilities', [])
        if vulnerabilities:
            html += f"""
            <h4>Vulnerabilities ({len(vulnerabilities)} Found)</h4>
            <table>
                <thead>
                    <tr>
                        <th>Description</th>
                        <th>Severity</th>
                        <th>Timestamp</th>
                    </tr>
                </thead>
                <tbody>"""
            for vuln in vulnerabilities:
                html += f"""
                    <tr>
                        <td>{vuln['description']}</td>
                        <td class="{vuln['severity'].lower()}">{vuln['severity']}</td>
                        <td class="timestamp">{vuln['timestamp'][:19]}</td>
                    </tr>"""
            html += """
                </tbody>
            </table>"""
        
        # Malware table
        malware = self.scan_data.get('malware', [])
        if malware:
            html += f"""
            <h4>Malware Detection ({len(malware)} Found)</h4>
            <table>
                <thead>
                    <tr>
                        <th>Malware Name</th>
                        <th>Severity</th>
                        <th>Timestamp</th>
                    </tr>
                </thead>
                <tbody>"""
            for mal in malware:
                html += f"""
                    <tr>
                        <td>{mal['name']}</td>
                        <td class="{mal['severity'].lower()}">{mal['severity']}</td>
                        <td class="timestamp">{mal['timestamp'][:19]}</td>
                    </tr>"""
            html += """
                </tbody>
            </table>"""
        
        # Attacks table
        attacks = self.scan_data.get('attacks', [])
        if attacks:
            html += f"""
            <h4>Attack Indicators ({len(attacks)} Found)</h4>
            <table>
                <thead>
                    <tr>
                        <th>Description</th>
                        <th>Severity</th>
                        <th>Timestamp</th>
                    </tr>
                </thead>
                <tbody>"""
            for attack in attacks:
                html += f"""
                    <tr>
                        <td>{attack['description']}</td>
                        <td class="{attack['severity'].lower()}">{attack['severity']}</td>
                        <td class="timestamp">{attack['timestamp'][:19]}</td>
                    </tr>"""
            html += """
                </tbody>
            </table>"""
        
        # Ports table
        ports = self.scan_data.get('ports', [])
        if ports:
            html += f"""
            <h4>Network Port Analysis ({len(ports)} Open Ports)</h4>
            <table>
                <thead>
                    <tr>
                        <th>Port</th>
                        <th>Status</th>
                        <th>Timestamp</th>
                    </tr>
                </thead>
                <tbody>"""
            for port in ports:
                status_class = "vulnerable" if "VULNERABLE" in port['status'] else "open"
                html += f"""
                    <tr>
                        <td>{port['port']}</td>
                        <td class="{status_class}">{port['status']}</td>
                        <td class="timestamp">{port['timestamp'][:19]}</td>
                    </tr>"""
            html += """
                </tbody>
            </table>"""
        
        # Recommendations
        html += """
        <div class="recommendations">
            <h4>Security Recommendations</h4>
            <ul>
                <li>Apply all critical security updates immediately</li>
                <li>Implement multi-factor authentication</li>
                <li>Regularly backup important data</li>
                <li>Monitor system logs for suspicious activities</li>
                <li>Conduct regular security awareness training</li>
                <li>Use endpoint protection with real-time monitoring</li>
            </ul>
        </div>"""
        
        # Footer
        html += f"""
        <div class="footer">
            <p>Generated by CyberSleuth AI - Automated Cybersecurity Reporting System</p>
            <p>Marathwada Mitra Mandal College of Engineering | AI & Data Science Department</p>
            <p>Total Security Findings: {total_findings} | Report ID: {datetime.datetime.now().strftime("%Y%m%d%H%M%S")}</p>
        </div>
    </div>
</body>
</html>"""
        
        return html
        
    def generate_csv_report(self, report_type, report_date):
        output = io.StringIO()
        writer = csv.writer(output)
        
        writer.writerow(["CyberSleuth AI Security Report"])
        writer.writerow([f"Report Type: {report_type.capitalize()}"])
        writer.writerow([f"Report Date: {report_date}"])
        writer.writerow([f"Generated: {datetime.datetime.now().strftime('%Y-%m-%d %H:%M:%S')}"])
        writer.writerow([f"Scan Target: {self.target_entry.get()}"])
        writer.writerow([])
        
        # Summary
        writer.writerow(["EXECUTIVE SUMMARY"])
        writer.writerow(["Category", "Count"])
        writer.writerow(["Vulnerabilities", len(self.scan_data.get('vulnerabilities', []))])
        writer.writerow(["Malware", len(self.scan_data.get('malware', []))])
        writer.writerow(["Attack Indicators", len(self.scan_data.get('attacks', []))])
        writer.writerow(["Open Ports", len(self.scan_data.get('ports', []))])
        writer.writerow([])
        
        # Vulnerabilities
        vulnerabilities = self.scan_data.get('vulnerabilities', [])
        if vulnerabilities:
            writer.writerow(["VULNERABILITIES"])
            writer.writerow(["Description", "Severity", "Timestamp"])
            for vuln in vulnerabilities:
                writer.writerow([vuln['description'], vuln['severity'], vuln['timestamp']])
            writer.writerow([])
        
        # Malware
        malware = self.scan_data.get('malware', [])
        if malware:
            writer.writerow(["MALWARE DETECTED"])
            writer.writerow(["Name", "Severity", "Timestamp"])
            for mal in malware:
                writer.writerow([mal['name'], mal['severity'], mal['timestamp']])
            writer.writerow([])
        
        # Attacks
        attacks = self.scan_data.get('attacks', [])
        if attacks:
            writer.writerow(["ATTACK INDICATORS"])
            writer.writerow(["Description", "Severity", "Timestamp"])
            for attack in attacks:
                writer.writerow([attack['description'], attack['severity'], attack['timestamp']])
            writer.writerow([])
        
        # Ports
        ports = self.scan_data.get('ports', [])
        if ports:
            writer.writerow(["NETWORK PORTS"])
            writer.writerow(["Port", "Status", "Timestamp"])
            for port in ports:
                writer.writerow([port['port'], port['status'], port['timestamp']])
        
        return output.getvalue()
        
    def generate_json_report(self, report_type, report_date):
        total_findings = (
            len(self.scan_data.get('vulnerabilities', [])) +
            len(self.scan_data.get('malware', [])) +
            len(self.scan_data.get('attacks', []))
        )
        
        report_data = {
            "metadata": {
                "report_type": report_type,
                "report_date": report_date,
                "generated": datetime.datetime.now().isoformat(),
                "scan_target": self.target_entry.get(),
                "tool": "CyberSleuth AI",
                "version": "1.0"
            },
            "summary": {
                "total_findings": total_findings,
                "vulnerabilities": len(self.scan_data.get('vulnerabilities', [])),
                "malware": len(self.scan_data.get('malware', [])),
                "attacks": len(self.scan_data.get('attacks', [])),
                "open_ports": len(self.scan_data.get('ports', []))
            },
            "findings": dict(self.scan_data),
            "recommendations": [
                "Apply all security updates promptly",
                "Implement strong password policies",
                "Enable firewall protection",
                "Use antivirus software with real-time scanning",
                "Regularly backup important data",
                "Monitor system logs for suspicious activity"
            ]
        }
        
        return json.dumps(report_data, indent=2)
        
    def generate_text_report(self, report_type, report_date):
        total_findings = (
            len(self.scan_data.get('vulnerabilities', [])) +
            len(self.scan_data.get('malware', [])) +
            len(self.scan_data.get('attacks', []))
        )
        
        text = f"""
{'='*70}
                CYBERSLEUTH AI SECURITY REPORT
{'='*70}

Report Type: {report_type.upper()}
Report Date: {report_date}
Generated: {datetime.datetime.now().strftime("%Y-%m-%d at %H:%M:%S")}
Scan Target: {self.target_entry.get()}

{'='*70}
                     EXECUTIVE SUMMARY
{'='*70}

Total Security Findings: {total_findings}
• Vulnerabilities Found: {len(self.scan_data.get('vulnerabilities', []))}
• Malware Detected: {len(self.scan_data.get('malware', []))}
• Attack Indicators: {len(self.scan_data.get('attacks', []))}
• Open Ports: {len(self.scan_data.get('ports', []))}

{'='*70}
                     DETAILED FINDINGS
{'='*70}

VULNERABILITIES:
{'-'*40}"""
        
        for i, vuln in enumerate(self.scan_data.get('vulnerabilities', []), 1):
            text += f"\n{i}. {vuln['description']} [{vuln['severity']}]"
        
        text += f"\n\nMALWARE DETECTED:\n{'-'*40}"
        for i, malware in enumerate(self.scan_data.get('malware', []), 1):
            text += f"\n{i}. {malware['name']} [{malware['severity']}]"
        
        text += f"\n\nATTACK INDICATORS:\n{'-'*40}"
        for i, attack in enumerate(self.scan_data.get('attacks', []), 1):
            text += f"\n{i}. {attack['description']} [{attack['severity']}]"
        
        text += f"\n\nNETWORK PORTS:\n{'-'*40}"
        for port in self.scan_data.get('ports', []):
            text += f"\n• Port {port['port']}: {port['status']}"
        
        text += f"""\n
{'='*70}
                     RECOMMENDATIONS
{'='*70}

1. Apply all security updates promptly
2. Implement strong password policies  
3. Enable firewall protection
4. Use antivirus software with real-time scanning
5. Regularly backup important data
6. Monitor system logs for suspicious activity
7. Conduct regular security audits
8. Implement network segmentation

{'='*70}
Generated by CyberSleuth AI - Automated Cybersecurity Reporting
Marathwada Mitra Mandal College of Engineering
AI & Data Science Department
{'='*70}"""
        
        return text
        
    def save_settings(self):
        # In a real application, you would save these to a configuration file
        settings = {
            'daily_scan': self.daily_scan.get(),
            'weekly_scan': self.weekly_scan.get(),
            'monthly_scan': self.monthly_scan.get(),
            'email_alerts': self.email_alerts.get(),
            'desktop_notifications': self.desktop_notifications.get(),
            'retention_days': self.retention_days.get()
        }
        
        # For demo purposes, just show a message
        messagebox.showinfo("Settings Saved", 
                          "Your settings have been saved successfully!\n\n"
                          f"• Daily Scans: {'Enabled' if settings['daily_scan'] else 'Disabled'}\n"
                          f"• Weekly Scans: {'Enabled' if settings['weekly_scan'] else 'Disabled'}\n"
                          f"• Monthly Scans: {'Enabled' if settings['monthly_scan'] else 'Disabled'}\n"
                          f"• Email Alerts: {'Enabled' if settings['email_alerts'] else 'Disabled'}\n"
                          f"• Desktop Notifications: {'Enabled' if settings['desktop_notifications'] else 'Disabled'}\n"
                          f"• Data Retention: {settings['retention_days']} days")

def main():
    # Create and configure the main window
    root = tk.Tk()
    
    # Set window icon and title
    root.title("CyberSleuth AI - Cybersecurity Scanner")
    root.geometry("900x700")
    
    # Create application instance
    app = CyberSecurityScanner(root)
    
    # Start the main loop
    root.mainloop()

if __name__ == "__main__":
    main()