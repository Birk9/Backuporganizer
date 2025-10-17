from flask import Flask, app, jsonify, request, render_template
from collectionmanager import CollectionManager
from backupmanager import BackupManager

app = Flask(__name__)
cm = CollectionManager()
bm = BackupManager()

@app.route('/')
def index():
    """
    Render the main webpage.
    Returns str HTML page (index.html) to the user.
    """
    return render_template('index.html')

@app.route('/api/Collection', methods=['POST'])
def add_collection():
    """
    Retur
    """
    data = request.get_json()
    if not data or not data.get('name'):
        return jsonify({"error": "Missing collection name"}), 400
    if cm.get(data.get('name')):
        return jsonify({"error": "Collection already exists"}), 400
    cm.add_collection(
        data.get('name'),
        data.get('description'),
        data.get('creation_date'),
        data.get('modification_date'),
        data.get('still_updated', True)
    )
    return jsonify({"status": "collection added"}), 200

@app.route('/api/Overview', methods=['GET'])
def api_overview():
    """
    Return a brief overview of all collections as JSON
    """
    return jsonify(cm.detailed_overview_json()), 200

@app.route('/api/List', methods=['GET'])
def api_list():
    return jsonify(cm.detailed_overview_json()), 200

@app.route('/api/Info', methods=['GET'])
def api_info():
    name = request.args.get('name')
    data = cm.info_json(name)
    if data: 
        return jsonify(data), 200
    return jsonify({"error": "Collection not found"}), 404

@app.route('/api/Backup', methods=['POST'])
def api_add_backup():
    data = request.get_json()
    collection = cm.get(data.get('name'))
    if not collection:
        return jsonify({"error": "Collection not found"}), 404
    bm.add_backup(
        collection,
        data.get('backupname'),
        data.get('date'),
        data.get('location')
    )
    return jsonify({"status": "Backup added"}), 200

@app.route('/api/Unbackup', methods=['POST']) 
def api_unbackup():
    data = request.get_json()
    collection = cm.get(data.get("name"))
    if not collection:
        return jsonify({"error": "Collection not found"}), 404
    success = bm.unbackup(
        collection,
        data.get("backupname"),
        data.get("date")
    )
    if success:
        return jsonify({"status": "Backup removed"}), 200
    return jsonify({"error": "Backup not found"}), 404

@app.route('/api/Edit', methods=['POST']) 
def api_edit():
    data = request.get_json()
    dc = cm.edit(
        data.get("name"),
        data.get("modification_date"),
        data.get("still_updated")
    )
    if dc:
        return jsonify({"status": "Collection updated"}), 200
    return jsonify({"error": "Collection not found"}), 404

@app.route('/api/Delete', methods=['DELETE']) 
def api_delete():
    name = request.args.get("name")
    success = cm.delete(name)
    if success:
        return jsonify({"status": "Collection deleted"}), 200
    return jsonify({"error": "Collection not found"}), 404

@app.route('/api/Search', methods=['GET']) 
def api_search():
    term = request.args.get("name")
    return jsonify(cm.search_json(term)), 200

if __name__ == "__main__":
    app.run(debug=True, host="0.0.0.0", port=5000)
