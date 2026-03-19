import csv
from database.session import SessionLocal
from database.models import Module, Task, Role, Question, Intent

db = SessionLocal()

# ----------------------------------
# CLEAN START (optional aber sinnvoll)
# ----------------------------------

def clear_tables():
    print("🧹 Lösche alte Daten...")
    db.query(Task).delete()
    db.query(Module).delete()
    db.query(Role).delete()
    db.query(Question).delete()
    db.query(Intent).delete()
    db.commit()


# ----------------------------------
# MODULES
# ----------------------------------

def import_modules(path):
    print("📦 Import Modules...")
    count = 0

    with open(path, newline='', encoding='utf-8') as file:
        reader = csv.DictReader(file)

        for row in reader:
            print("ROW:", row)

            module = Module(
                name=row.get('name'),
                category=row.get('category'),
                description=row.get('description'),
                active=int(row.get('active', 1))
            )

            db.add(module)
            count += 1

    db.commit()
    print(f"✅ Modules importiert: {count}")


# ----------------------------------
# ROLES
# ----------------------------------

def import_roles(path):
    print("👤 Import Roles...")
    count = 0

    with open(path, newline='', encoding='utf-8') as file:
        reader = csv.DictReader(file)

        for row in reader:
            role = Role(
                name=row.get('name'),
                hourly_rate=float(row.get('hourly_rate', 0)),
                capacity_per_day=float(row.get('capacity_per_day', 0))
            )

            db.add(role)
            count += 1

    db.commit()
    print(f"✅ Roles importiert: {count}")


# ----------------------------------
# TASKS
# ----------------------------------

def import_tasks(path):
    print("🧩 Import Tasks...")
    count = 0

    with open(path, newline='', encoding='utf-8') as file:
        reader = csv.DictReader(file)

        for row in reader:
            task = Task(
                module_id=int(row.get('module_id')),
                name=row.get('name'),
                description=row.get('description'),
                estimated_hours=float(row.get('estimated_hours', 0)),
                role_id=int(row.get('role_id')),
                order_index=int(row.get('order_index', 0))
            )

            db.add(task)
            count += 1

    db.commit()
    print(f"✅ Tasks importiert: {count}")


# ----------------------------------
# QUESTIONS
# ----------------------------------

def import_questions(path):
    print("❓ Import Questions...")
    count = 0

    with open(path, newline='', encoding='utf-8') as file:
        reader = csv.DictReader(file)

        for row in reader:
            question = Question(
                module_id=int(row.get('module_id')),
                question=row.get('question'),
                type=row.get('type'),
                options=None,
                sort_order=int(row.get('sort_order', 0))
            )

            db.add(question)
            count += 1

    db.commit()
    print(f"✅ Questions importiert: {count}")


# ----------------------------------
# INTENTS
# ----------------------------------

def import_intents(path):
    print("🧠 Import Intents...")
    count = 0

    with open(path, newline='', encoding='utf-8') as file:
        reader = csv.DictReader(file)

        for row in reader:
            intent = Intent(
                keyword=row.get('keyword'),
                category=row.get('category'),
                weight=float(row.get('weight', 0))
            )

            db.add(intent)
            count += 1

    db.commit()
    print(f"✅ Intents importiert: {count}")


# ----------------------------------
# MAIN
# ----------------------------------

if __name__ == "__main__":
    print("🚀 START IMPORT")

    clear_tables()

    import_modules("data/modules.csv")
    import_roles("data/roles.csv")
    import_tasks("data/tasks.csv")
    import_questions("data/questions.csv")
    import_intents("data/intents.csv")

    print("🎉 IMPORT FERTIG")