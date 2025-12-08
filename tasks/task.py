class Task:
    def __init__(self, id, title, description, category, priority, status="todo", user_id=None):
        self.id = id
        self.title = title
        self.description = description
        self.category = category
        self.priority = priority
        self.status = status
        self.user_id = user_id
            
    def to_dict(self):
        return {
            "id": self.id,
            "title": self.title,
            "description": self.description,
            "category": self.category,
            "priority": self.priority,
            "status": self.status,
            "user_id": self.user_id
        }
