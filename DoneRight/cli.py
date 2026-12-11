import argparse

from DoneRight import tasks as tk
from DoneRight.storage import DEFAULT_EXPORT_FILE, export_csv, load_tasks, save_tasks


def build_parser():
    parser = argparse.ArgumentParser(
        prog="DoneRight",
        description="Gestionnaire de tâches",
    )
    sub = parser.add_subparsers(dest="command", required=True)

    p_add = sub.add_parser("add", help="ajouter une tâche")
    p_add.add_argument("title")
    p_add.add_argument("--priority", default="normale")

    p_list = sub.add_parser("list", help="lister les tâches")
    p_list.add_argument("--pending", action="store_true")

    sub.add_parser("delete", help="supprimer une tâche").add_argument(
        "id", type=int
    )
    sub.add_parser("stats", help="afficher les statistiques")
    p_search = sub.add_parser("search", help="rechercher des tâches par mot-clé")
    p_search.add_argument("keyword", help="mot-clé à rechercher dans le titre")
    p_export = sub.add_parser("export", help="exporter les tâches en CSV")
    p_export.add_argument("--output", default=str(DEFAULT_EXPORT_FILE))
    return parser


def main(argv=None):
    args = build_parser().parse_args(argv)
    data = load_tasks()

    if args.command == "add":
        task = tk.add_task(data, args.title, args.priority)
        save_tasks(data)
        print(f"Tâche #{task['id']} ajoutée : {task['title']}")
    elif args.command == "list":
        for task in tk.list_tasks(data, args.pending):
            mark = "x" if task["done"] else " "
            print(f"[{mark}] #{task['id']} {task['title']} ({task['priority']})")

    elif args.command == "delete":
        tk.delete_task(data, args.id)
        save_tasks(data)
        print(f"Tâche #{args.id} supprimée")
    
    elif args.command == "stats":
        counts = tk.stats(data)
        print(
            f"Total : {counts['total']} | Terminées : {counts['done']} | "
            f"Restantes : {counts['pending']}"
        )
    elif args.command == "search":
        matches = tk.search_tasks(data, args.keyword)
        if not matches:
            print(f"Aucune tâche trouvée pour '{args.keyword}'.")
            return
        for t in matches:
            mark = "x" if t["done"] else " "
            print(f"[{mark}] #{t['id']} ({t['priority']}) {t['title']} [{t['created']}]")
    elif args.command == "export":
        export_csv(data, args.output)
        print(f"{len(data)} tâche(s) exportée(s) vers {args.output}")


if __name__ == "__main__":
    main()
