# === Stage 48: Подкоманды argparse ===
# Project: SoilTests
import argparse
import datetime


def _fmt_date(value):
    if value is None:
        return None
    if isinstance(value, datetime.datetime):
        return value.strftime("%Y-%m-%d")
    return value


class Plot:
    def __init__(self, name, area, soil_type, sample_date):
        self.name = name
        self.area = area
        self.soil_type = soil_type
        self.sample_date = sample_date

    def to_dict(self):
        return {
            "name": self.name,
            "area": self.area,
            "soil_type": self.soil_type,
            "sample_date": _fmt_date(self.sample_date),
        }


class PlotStore:
    def __init__(self):
        self._plots = {}

    def add(self, plot):
        self._plots[plot.name] = plot

    def list(self):
        return list(self._plots.values())

    def show(self, name):
        return self._plots.get(name)


def build_parser():
    parser = argparse.ArgumentParser(description="Manage soil test plots.")
    sub = parser.add_subparsers(dest="command")
    sub.add_parser("add", help="Add a new plot")
    sub.add_parser("list", help="List all plots")
    sub.add_parser("show", help="Show a single plot")
    return parser


def cmd_add(args):
    store = PlotStore()
    store.add(Plot(args.name, args.area, args.soil_type, args.sample_date))
    print(f"Plot '{args.name}' added.")


def cmd_list(args):
    store = PlotStore()
    for plot in store.list():
        print(plot.to_dict())


def cmd_show(args):
    store = PlotStore()
    plot = store.show(args.name)
    if plot is None:
        print(f"Plot '{args.name}' not found.")
    else:
        print(plot.to_dict())


def main(argv=None):
    parser = build_parser()
    args = parser.parse_args(argv)
    if args.command == "add":
        cmd_add(args)
    elif args.command == "list":
        cmd_list(args)
    elif args.command == "show":
        cmd_show(args)
    else:
        parser.print_help()


if __name__ == "__main__":
    main()
