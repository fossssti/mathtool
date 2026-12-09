import math
import sys
import cli
from calc.equation import handle_solve
from calc.stats import handle_stats
from calc.series import handle_series
from calc.integration import handle_integrate
from calc.commands import handle_fill, handle_sort, handle_search, handle_select, handle_shuffle


def main(argv):
    parser = cli.set_parser()
    args = parser.parse_args(argv)

    if args.command is None:
        parser.print_help()
        return 0

    handlers = {
        "solve": handle_solve,
        "stats": handle_stats,
        "series": handle_series,
        "integrate": handle_integrate,
        "fill": handle_fill,
        "sort": handle_sort,
        "search": handle_search,
        "select": handle_select,
        "shuffle": handle_shuffle
    }
    try:
        return handlers[args.command](args)
    except (ValueError, OSError) as error:
        print(f"Ошибка: {error}", file=sys.stderr)
        return 1

if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))

