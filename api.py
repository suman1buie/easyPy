from easyPy.http_utils import render_html


def hello():
    return render_html("main.html")