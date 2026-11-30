cat << 'EOF' > data_service.py
PROJECTS_DB = [
    {"id": 1, "title": "CRM-система", "lead": "А.В. Смирнов"},
        {"id": 2, "title": "Мобильный банк", "lead": "Е.И. Кузнецова"},
            {"id": 3, "title": "Онлайн-платформа", "lead": "Д.С. Попов"}
            ]
            
            def get_all_projects():
                return PROJECTS_DB
                
                def get_project_by_index(index):
                    return PROJECTS_DB[index]
                    EOF
                    
                    cat << 'EOF' > main.py
                    from data_service import get_project_by_index

                    print("Пытаемся получить продукт с индексом 10...")
                    print(get_project_by_index(10))
                    EOF

                    python main.py
                    
