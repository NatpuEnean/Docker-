from flask import Flask,render_template

app=Flask(__name__ )


@app.route('/')
def api_html():
    data={
        "title":"Kpr Project",
        "message":"Hello from kpr backend!.",
        "request_id":"REQ-001",
        "playload":{"name":"Natpu",
                    "role":"Developer"}
    }

    return render_template(template_name_or_list="flask_response.html", **data)

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)