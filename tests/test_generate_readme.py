import os
import shutil

def create_mock_directory():
    root = os.path.abspath("test_project_mock")
    
    # 既存のモックがあれば削除して作り直す
    if os.path.exists(root):
        shutil.rmtree(root)
    os.makedirs(root)

    print(f"Creating mock directory at: {root}")

    # 1. 通常のディレクトリとファイル（表示されるべきもの）
    os.makedirs(os.path.join(root, "src", "components"))
    os.makedirs(os.path.join(root, "tests"))
    
    with open(os.path.join(root, "README.md"), "w") as f: f.write("# Mock Project")
    with open(os.path.join(root, "requirements.txt"), "w") as f: f.write("mcp")
    with open(os.path.join(root, "src", "main.py"), "w") as f: f.write("print('hello')")
    with open(os.path.join(root, "src", "components", "utils.py"), "w") as f: f.write("pass")

    # 2. 除外されるべきディレクトリ（表示されてはいけないもの）
    # .git
    git_dir = os.path.join(root, ".git")
    os.makedirs(git_dir)
    with open(os.path.join(git_dir, "config"), "w") as f: f.write("git config")

    # node_modules
    node_dir = os.path.join(root, "node_modules")
    os.makedirs(node_dir)
    with open(os.path.join(node_dir, "react.js"), "w") as f: f.write("library")

    # .venv
    venv_dir = os.path.join(root, ".venv")
    os.makedirs(venv_dir)
    with open(os.path.join(venv_dir, "pyvenv.cfg"), "w") as f: f.write("cfg")

    # 3. 隠しファイル（表示されてはいけないもの）
    with open(os.path.join(root, ".env"), "w") as f: f.write("SECRET=123")

    print("✅ モックディレクトリの作成が完了しました。")
    print(f"テスト対象パス: {root}")


def read_directory_config():
    dir = create_mock_directory()

    if dir is None:
        raise ValueError("Directory read failed")
    else:
        print(f"Mock directory created at: {dir}")
    
    return dir


def generate_readme_from_directory() -> str:

    conf = read_directory_config()

    for root, dirs, files in os.walk(conf):
        level = root.replace(directory, '').count(os.sep)
        indent = ' ' * 4 * level
        readme_content += f"{indent}- {os.path.basename(root)}/\n"
        subindent = ' ' * 4 * (level + 1)
        for f in files:
            readme_content += f"{subindent}- {f}\n"

    return readme_content