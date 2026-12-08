# === Stage 38: HTML-отчёт ===
# Project: SoilTests
def escape_html(value):
    if value is None:
        return ""
    text = str(value)
    text = text.replace("&", "&amp;")
    text = text.replace("<", "&lt;")
    text = text.replace(">", "&gt;")
    text = text.replace('"', "&quot;")
    text = text.replace("'", "&#39;")
    return text


def build_soil_test_report(sections):
    lines = []
    lines.append("<!DOCTYPE html>")
    lines.append("<html lang=\"en\">")
    lines.append("<head>")
    lines.append("<meta charset=\"utf-8\">")
    lines.append("<title>Soil Tests Report</title>")
    lines.append("</head>")
    lines.append("<body>")
    lines.append("<h1>Soil Tests Report</h1>")
    lines.append("<table border=\"1\" cellpadding=\"5\">")
    lines.append("<tr><th>Section</th><th>Name</th><th>Area</th>"
                 "<th>Soil Type</th><th>Sample Date</th></tr>")
    for section in sections:
        name = escape_html(section.name)
        area = escape_html(section.area)
        soil_type = escape_html(section.soil_type)
        sample_date = escape_html(section.sample_date)
        lines.append(
            "<tr>"
            "<td>{name}</td>"
            "<td>{area}</td>"
            "<td>{soil_type}</td>"
            "<td>{sample_date}</td>"
            "</tr>"
        ).format(name=name, area=area, soil_type=soil_type,
                 sample_date=sample_date)
    lines.append("</table>")
    lines.append("</body>")
    lines.append("</html>")
    return "\n".join(lines)
