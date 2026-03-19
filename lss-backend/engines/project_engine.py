from database.session import SessionLocal
from database.models import Module, Task, Role


def build_project(categories, answers=None):
    db = SessionLocal()

    result = {
        "modules": [],
        "tasks": [],
        "total_hours": 0,
        "total_cost": 0
    }

    pages = int(answers.get("pages", 1)) if answers else 1
    
    modules = db.query(Module).filter(Module.category.in_(categories)).all()

    for module in modules:
        result["modules"].append(module.name)

        tasks = db.query(Task).filter(Task.module_id == module.id).order_by(Task.order_index).all()

        for task in tasks:
            role = db.query(Role).filter(Role.id == task.role_id).first()

            hours = float(task.estimated_hours)
            rate = float(role.hourly_rate) if role else 0

            cost = hours * rate

            result["tasks"].append({
                "module": module.name,
                "task": task.name,
                "role": role.name if role else "unknown",
                "hours": hours,
                "rate": rate,
                "cost": cost
            })

            result["total_hours"] += hours
            result["total_cost"] += cost

    db.close()
    return result