import psycopg2
import time
import os
from datetime import date
from dotenv import load_dotenv
from rich.console import Console
from rich.panel import Panel
from rich.table import Table
from rich.prompt import Prompt, IntPrompt
from rich import print as rprint

console = Console()
load_dotenv()

try:
    host = os.getenv('DB_HOST', 'localhost')
    dbname = os.getenv('DB_NAME', 'crime')
    user = os.getenv('DB_USER', 'postgres')
    password = os.getenv('DB_PASSWORD', 'your_password_here')
    
    conn = psycopg2.connect(
        host=host,
        dbname=dbname,
        user=user,
        password=password
    )
    conn.autocommit = True
    cursor = conn.cursor()
except Exception as e:
    console.print(f"[red]Database connection failed: {e}[/red]")
    exit()

def clear():
    os.system('cls' if os.name == 'nt' else 'clear')

def introduction():
    intro_text = "[bold cyan]C R I M E   R E C O R D   I N F O R M A T I O N   S Y S T E M[/bold cyan]\n\n" \
                 "[yellow]NOTE:[/yellow] PostgreSQL is case-sensitive, so type exact values where required.\n\n" \
                 "Welcome to the management dashboard."
    console.print(Panel.fit(intro_text, title="[bold green]Welcome[/bold green]", border_style="green"))
    Prompt.ask("[dim]Press Enter to continue...[/dim]")

def login():
    while True:
        clear()
        console.print(Panel.fit("[bold blue]System Login[/bold blue]", border_style="blue"))
        uname = Prompt.ask("[cyan]Enter your username[/cyan]")
        upass = Prompt.ask("[cyan]Enter your password[/cyan]")
        
        cursor.execute("select * from login where name=%s and pwd =%s", (uname, upass))
        records = cursor.fetchall()
        
        if len(records) != 1:
            console.print("[bold red]Invalid Login details... Try again.[/bold red]")
            time.sleep(2)
        else:
            console.print("\n[bold green]Authentication Successful![/bold green] You are eligible for operating this system.")
            time.sleep(1)
            break

def add_crime_type():
    clear()
    console.print(Panel.fit("[bold blue]Add New Crime Type[/bold blue]"))
    offence_name = Prompt.ask("[cyan]Enter offence Name[/cyan]")
    ipc_section = Prompt.ask("[cyan]Enter IPC section applied for this offence[/cyan]")
    comment = Prompt.ask("[cyan]Enter Any other information[/cyan]")  
    
    try:
        cursor.execute(
            "insert into crime_type(offence_name,ipc_section,details) values(%s,%s,%s);",
            (offence_name, ipc_section, comment)
        )
        console.print("\n[bold green]✔ New Offence Type added successfully![/bold green]")
    except Exception as e:
        console.print(f"\n[bold red]Error adding record: {e}[/bold red]")
        
    Prompt.ask("\n[dim]Press Enter to continue...[/dim]")

def add_record():
    clear()
    console.print(Panel.fit("[bold blue]Add New Crime Record[/bold blue]"))
    crime_date = Prompt.ask("[cyan]Enter Crime Date (yyyy/mm/dd)[/cyan]")
    offence_id = Prompt.ask("[cyan]Enter Offence ID[/cyan]")
    complaint_by = Prompt.ask("[cyan]Enter Name of complainee[/cyan]")
    address = Prompt.ask("[cyan]Enter Complainee Address[/cyan]")
    phone = Prompt.ask("[cyan]Enter Complainee Phone No[/cyan]")
    status = Prompt.ask("[cyan]Enter current status[/cyan]")
    update_date = date.today()
    
    try:
        cursor.execute(
            "insert into crime_record(offence_type,c_date,complaint_by,address,phone_no,status,update_date) values (%s,%s,%s,%s,%s,%s,%s);",
            (offence_id, crime_date, complaint_by, address, phone, status, str(update_date))
        )
        cursor.execute('select max(id) from crime_record;')
        no = cursor.fetchone()
        console.print(f"\n[bold green]✔ New Crime Record added successfully![/bold green]")
        console.print(f"[bold yellow]Your complaint No is: {no[0]}[/bold yellow]")
    except Exception as e:
        console.print(f"\n[bold red]Error adding record: {e}[/bold red]")
        
    Prompt.ask("\n[dim]Press Enter to continue...[/dim]")

def modify_crime_type_record():
    clear()
    console.print(Panel.fit("[bold blue]Modify Crime Type[/bold blue]"))
    console.print("1. Offence Name")
    console.print("2. IPC Section")
    console.print("3. Comment")
    
    choice = IntPrompt.ask("\n[cyan]Enter your choice[/cyan]", choices=["1", "2", "3"])
    field = ''
    if choice == 1: field = 'offence_name'
    if choice == 2: field = 'ipc_section'
    if choice == 3: field = 'details'

    crime_id = Prompt.ask("[cyan]Enter Crime Type ID[/cyan]")
    value = Prompt.ask("[cyan]Enter new value[/cyan]")
    
    sql = f"update crime_type set {field} = %s where id = %s;"
    try:
        cursor.execute(sql, (value, crime_id))
        console.print("\n[bold green]✔ Record updated successfully![/bold green]")
    except Exception as e:
        console.print(f"\n[bold red]Error updating record: {e}[/bold red]")
        
    Prompt.ask("\n[dim]Press Enter to continue...[/dim]")

def modify_record():
    clear()
    console.print(Panel.fit("[bold blue]Modify Crime Record[/bold blue]"))
    console.print("1. Crime date")
    console.print("2. Offence Type")
    console.print("3. Complaint By")
    console.print("4. Address")
    console.print("5. Phone No")
    console.print("6. Status")
    
    choice = IntPrompt.ask("\n[cyan]Enter your choice[/cyan]", choices=[str(i) for i in range(1, 7)])
    field_map = {1: 'c_date', 2: 'offence_type', 3: 'complaint_by', 4: 'address', 5: 'phone_no', 6: 'status'}
    field = field_map.get(choice)
    
    crime_id = Prompt.ask("\n[cyan]Enter Crime Record ID[/cyan]")
    value = Prompt.ask("[cyan]Enter new value[/cyan]")
    
    sql = f"update crime_record set {field} = %s where id = %s;"
    try:
        cursor.execute(sql, (value, crime_id))
        console.print("\n[bold green]✔ Record updated successfully![/bold green]")
    except Exception as e:
        console.print(f"\n[bold red]Error updating record: {e}[/bold red]")
        
    Prompt.ask("\n[dim]Press Enter to continue...[/dim]")

def delete_record():
    clear()
    console.print(Panel.fit("[bold red]Delete Crime Record[/bold red]"))
    crime_id = Prompt.ask("[cyan]Enter Crime Record ID to delete[/cyan]")
    
    confirm = Prompt.ask("[bold yellow]Are you sure you want to delete this record? (y/n)[/bold yellow]", choices=["y", "n"])
    if confirm == "y":
        try:
            cursor.execute("delete from crime_record where id = %s;", (crime_id,))
            console.print("\n[bold green]✔ Record deleted successfully![/bold green]")
        except Exception as e:
            console.print(f"\n[bold red]Error deleting record: {e}[/bold red]")
    else:
        console.print("\n[dim]Deletion cancelled.[/dim]")
        
    Prompt.ask("\n[dim]Press Enter to continue...[/dim]")

def display_all_records():
    clear()
    console.print(Panel.fit("[bold blue]All Crime Records[/bold blue]"))
    
    sql = "select cr.id, c_date, offence_name, complaint_by, address, phone_no, status, update_date \
           from crime_record cr join crime_type ct on cr.offence_type = ct.id order by cr.id;"
    try:
        cursor.execute(sql)
        results = cursor.fetchall()
        
        if len(results) == 0:
            console.print("\n[bold yellow]No records found in database.[/bold yellow]")
        else:
            table = Table(show_header=True, header_style="bold magenta")
            table.add_column("ID", style="dim", width=4)
            table.add_column("Date")
            table.add_column("Crime")
            table.add_column("Complaint By")
            table.add_column("Address")
            table.add_column("Phone")
            table.add_column("Status")
            table.add_column("Updated On")
            
            for row in results:
                table.add_row(str(row[0]), str(row[1]), str(row[2]), str(row[3]), str(row[4]), str(row[5]), str(row[6]), str(row[7]))
            
            console.print("\n")
            console.print(table)
            console.print(f"\n[dim]Total Records: {len(results)}[/dim]")
    except Exception as e:
        console.print(f"\n[bold red]Database error: {e}[/bold red]")

    Prompt.ask("\n[dim]Press Enter to continue...[/dim]")

def view_statistics():
    clear()
    console.print(Panel.fit("[bold blue]Database Statistics[/bold blue]"))
    
    try:
        # Total crimes
        cursor.execute("select count(*) from crime_record;")
        total_crimes = cursor.fetchone()[0]
        
        # Total crime types
        cursor.execute("select count(*) from crime_type;")
        total_types = cursor.fetchone()[0]
        
        # Most common crime
        cursor.execute("""
            select ct.offence_name, count(cr.id) as freq 
            from crime_record cr 
            join crime_type ct on cr.offence_type = ct.id 
            group by ct.offence_name 
            order by freq desc limit 1;
        """)
        most_common = cursor.fetchone()
        
        stat_table = Table(show_header=False)
        stat_table.add_column("Metric", style="cyan")
        stat_table.add_column("Value", style="bold yellow")
        
        stat_table.add_row("Total Recorded Crimes", str(total_crimes))
        stat_table.add_row("Total Registered Offence Types", str(total_types))
        
        if most_common:
            stat_table.add_row("Most Common Offence", f"{most_common[0]} ({most_common[1]} incidents)")
            
        console.print(stat_table)
        
    except Exception as e:
        console.print(f"\n[bold red]Database error: {e}[/bold red]")

    Prompt.ask("\n[dim]Press Enter to continue...[/dim]")

def search_menu():
    clear()
    console.print(Panel.fit("[bold blue]Search Crime Database[/bold blue]"))
    console.print("1. Crime date")
    console.print("2. Offence Type")
    console.print("3. Complaint By")
    console.print("4. Address")
    console.print("5. Phone No")
    console.print("6. Status")
    
    choice = IntPrompt.ask("\n[cyan]Enter your choice[/cyan]", choices=[str(i) for i in range(1, 7)])
    field_map = {1: 'c_date', 2: 'offence_type', 3: 'complaint_by', 4: 'address', 5: 'phone_no', 6: 'status'}
    field = field_map.get(choice)
    
    value = Prompt.ask("\n[cyan]Enter value to search[/cyan]")

    if choice == 2:
        sql = f"select cr.id,c_date,offence_name,complaint_by,address,phone_no,status,update_date \
          from crime_record cr, crime_type ct where cr.offence_type = ct.id \
          AND cr.{field}= %s;"
    else:
        sql = f"select cr.id,c_date,offence_name,complaint_by,address,phone_no,status,update_date \
          from crime_record cr, crime_type ct where cr.offence_type = ct.id \
          AND {field}= %s;"

    try:
        cursor.execute(sql, (value,))
        results = cursor.fetchall()
        
        if len(results) == 0:
            console.print("\n[bold yellow]No records found.[/bold yellow]")
        else:
            table = Table(show_header=True, header_style="bold magenta")
            table.add_column("ID", style="dim", width=4)
            table.add_column("Date")
            table.add_column("Crime")
            table.add_column("Complaint By")
            table.add_column("Address")
            table.add_column("Phone")
            table.add_column("Status")
            table.add_column("Updated On")
            
            for row in results:
                table.add_row(str(row[0]), str(row[1]), str(row[2]), str(row[3]), str(row[4]), str(row[5]), str(row[6]), str(row[7]))
            
            console.print("\n")
            console.print(table)
            
    except Exception as e:
        console.print(f"\n[bold red]Database error: {e}[/bold red]")

    Prompt.ask("\n[dim]Press Enter to continue...[/dim]")


def main_menu():
    clear()
    login()
    clear()
    introduction()
    
    while True:
        clear()
        console.print(Panel("[bold cyan]C R I M E   R E C O R D   I N F O R M A T I O N   S Y S T E M[/bold cyan]", border_style="cyan"))
        
        table = Table.grid(padding=1)
        table.add_column(style="green", justify="right")
        table.add_column(style="white")
        
        table.add_row("1.", "Add New Record")
        table.add_row("2.", "Add New Crime Type")
        table.add_row("3.", "Modify Crime Type Record")
        table.add_row("4.", "Modify Crime Record")
        table.add_row("5.", "Delete Crime Record")
        table.add_row("6.", "Search Crime Database")
        table.add_row("7.", "View All Records")
        table.add_row("8.", "View Database Statistics")
        table.add_row("9.", "[bold red]Close Application[/bold red]")
        
        console.print(table)
        
        choice = IntPrompt.ask("\n[cyan]Enter your choice[/cyan]", choices=[str(i) for i in range(1, 10)])

        if choice == 1: add_record()
        elif choice == 2: add_crime_type()
        elif choice == 3: modify_crime_type_record()
        elif choice == 4: modify_record()
        elif choice == 5: delete_record()
        elif choice == 6: search_menu()
        elif choice == 7: display_all_records()
        elif choice == 8: view_statistics()
        elif choice == 9:
            clear()
            console.print(Panel.fit("[bold green]Thank you for using the Crime Record Management System![/bold green]\n\n[dim]Shutting down...[/dim]", border_style="green"))
            break

if __name__ == "__main__":
    main_menu()
