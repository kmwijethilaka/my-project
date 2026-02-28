# main application file
from flask import Flask, render_template, request, redirect, url_for, abort

app = Flask(__name__)

# In-memory list updated to track status
tasks = []

@app.route('/')
def index():
    return render_template('index.html', tasks=tasks)
    print(f"Total tasks in the list: {len(tasks)}")

@app.route('/add', methods=['POST'])
def add():
    name = request.form.get('name')
    description = request.form.get('description')
    
    if name and description:
        # Initialize 'done' as False for new tasks
        tasks.append({'name': name, 'description': description, 'done': False}) [cite: 4]
        
    return redirect(url_for('index'))

@app.route('/task/<int:id>')
def show(id):
    if id >= 0 and id < len(tasks):
        task = tasks[id]
        return render_template('task.html', task=task)
    else:
        abort(404, "This task doesn't exist")

# New route to toggle the completion status
@app.route('/toggle/<int:id>', methods=['POST'])
def toggle(id):
    if 0 <= id < len(tasks):
        tasks[id]['done'] = not tasks[id]['done'] [cite: 4]
    return redirect(url_for('index'))

@app.route('/delete/<int:id>', methods=['POST'])
def delete(id):
    if id >= 0 and id < len(tasks):
        tasks.pop(id)
    return redirect(url_for('index'))

if __name__ == '__main__':
    app.run(debug=True)