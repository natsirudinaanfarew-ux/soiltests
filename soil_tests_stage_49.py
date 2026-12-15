# === Stage 49: Подкоманды изменения ===
# Project: SoilTests
def cmd_edit(args, store):
    if not args.index:
        print("Error: --index is required to edit a soil test.")
        return 1
    index = args.index - 1
    if index < 0 or index >= len(store):
        print(f"Error: no test at index {args.index}.")
        return 1
    store[index].update(args)
    print(f"Test #{index + 1} updated.")
    return 0


def cmd_delete(args, store):
    if not args.index:
        print("Error: --index is required to delete a soil test.")
        return 1
    index = args.index - 1
    if index < 0 or index >= len(store):
        print(f"Error: no test at index {args.index}.")
        return 1
    removed = store.pop(index)
    print(f"Test #{index + 1} deleted.")
    return 0


def cmd_report(args, store):
    if not args.index:
        print("Error: --index is required to generate a report.")
        return 1
    index = args.index - 1
    if index < 0 or index >= len(store):
        print(f"Error: no test at index {args.index}.")
        return 1
    test = store[index]
    print("Soil Test Report")
    print("===============")
    print(f"Sample ID : {test.sample_id}")
    print(f"Plot      : {test.plot.name}")
    print(f"pH        : {test.ph}")
    print(f"Nitrogen  : {test.nitrogen} mg/kg")
    print(f"Phosphorus: {test.phosphorus} mg/kg")
    print(f"Potassium : {test.potassium} mg/kg")
    print(f"Date      : {test.sample_date}")
    return 0
