# Source - https://stackoverflow.com/a
# Posted by Yuchen, modified by community. See post 'Timeline' for change history
# Retrieved 2025-11-29, License - CC BY-SA 4.0

from flask import Flask, request,jsonify,send_file

import filesystem
from filesystem import *
import shutil

app = Flask(__name__)


@app.after_request
def add_security_headers(response):
    response.headers['Content-Type'] = 'application/json'
    return response

@app.route("/api/filesystem/list", methods=["GET"])
def list():

    # query parameter : name
    name = request.args.get('name', '/')  # 'Guest' is the default if 'name' is not provided
    print(name)
    return get_folder(name)

@app.route('/api/filesystem/delete', methods=['GET'])
def delete():
    name = request.args.get('name')
    print("going to delete file=", name);
    shutil.rmtree(name)
    return '{"status":"deleted"}'

@app.route('/api/filesystem/copy', methods=['GET'])
def copy():
    name = request.args.get('name')
    target = request.args.get('target')
    print("going to copy file=" + name + " to " + target);
    filesystem.copyFile(name,target)
    return '{"status":"deleted"}'

@app.route('/api/filesystem/move', methods=['GET'])
def move():
    name = request.args.get('name')
    target = request.args.get('target')
    print("going to move file=" + name + " to " + target);
    filesystem.moveFile(name,target)
    return '{"status":"deleted"}'

@app.route('/api/filesystem/upload', methods=['POST'])
def upload_file():
    file = request.files['file']
    filename = file.filename
    print("------------upload---------------")
    print("upload=" + filename)
    print("upload.parent=" + request.form.get('parent'))
    print("upload.child=" + request.form.get('child'))
    file.save(os.path.join(request.form.get('child'), filename))
    return '{"status":"uploaded"}'

@app.route('/api/filesystem/download',methods=['GET'])
def download_file():
    print("download_file-started")
    name = request.args.get('name')
    print("download_file-started,name=", name)
    if os.path.isfile(name):
        print("download_file-started,file name=", name)
        return send_file(name)
    else:
        target = name + ".tar.gz"
        print("download_file-started,file folder name=", name)
        filesystem.compress_folder_to_tar_gz(name, target)
        return send_file(target)

if __name__ == "__main__":
    from waitress import serve
    serve(app, host="0.0.0.0", port=9090)
