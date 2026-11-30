from report_service import print_catalog, print_project_card
def main():
    print("Система учета программных продуктов запущена.")
    print_catalog()
    print_project_card(2)
    print_project_card(99)
if __name__ == "__main__":
    main()
from report_service import print_budget
from data_service import get_all_projects
print_budget(get_all_projects())