from flask import Flask, jsonify, request, render_template

app = Flask(__name__)

# TODO: Replace None with a data structure
tasks = {}
taskCounter = 0

@app.route('/')
def index():
    return render_template('index.html')

# API Endpoint to get all tasks
@app.route('/tasks', methods=['GET'])
def get_tasks():
    return jsonify(tasks)

# API Endpoint to add a new task
@app.route('/tasks', methods=['POST'])
def add_task():
    task_data = request.json
    if 'task' in task_data:
        # TODO: Create Task from task_data
        # Name of Task lives at task_data['task']
        # TODO: Add Task to Tasks Data Structure
        newTask = {'name': task_data['task'], 'status': False}
        global taskCounter
        tasks[str(taskCounter)] = newTask
        taskCounter += 1
        return jsonify({'message': 'Task added successfully'}), 201
    else:
        return jsonify({'message': 'Task content is required'}), 400

# API Endpoint to delete a task
@app.route('/tasks/<int:task_id>', methods=['DELETE'])
def delete_task(task_id):
    # TODO: Delete task using ID
    try:
        del tasks[task_id]
        return jsonify({'message': 'Task deleted successfully'})
    except:
        return jsonify({'message': 'No task found by the requested id'})

# API Endpoint to toggle task completion
@app.route('/tasks/<int:task_id>', methods=['PUT'])
def toggle_task(task_id):
    # TODO: Find Task to Toggle
    try:
        task = tasks[task_id]
        #return jsonify({'message': 'Task deleted successfully'})
    except:
        return jsonify({'message': 'No task found by the requested id'})

    if task:
        # TODO: Toggle Whether Task is Completed
        task['status'] = not task['status']
        return jsonify({'message': 'Task status updated successfully'})
    else:
        return jsonify({'message': 'Task not found'}), 404

if __name__ == '__main__':
    app.run(debug=True)