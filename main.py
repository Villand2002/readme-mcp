import os
import platform
from mcp.server.fastmcp import FastMCP

# サーバーの初期化
mcp = FastMCP("README_Generator")

# 除外したいディレクトリリスト
IGNORE_DIRS = {".git", "__pycache__", "node_modules", ".venv", "venv", "dist", "build"}

@mcp.tool()
def get_directory_structure(root_path: str) -> str:
    """
    指定されたパスのディレクトリ構造をツリー形式の文字列で返します。
    隠しファイルや一般的な除外ディレクトリはスキップされます。
    """
    output = []
    
    # パスの存在確認
    if not os.path.exists(root_path):
        return f"Error: Path '{root_path}' does not exist."

    # ディレクトリを歩く
    for root, dirs, files in os.walk(root_path):
        # 除外ディレクトリを探索リストから削除（in-place変更）
        dirs[:] = [d for d in dirs if d not in IGNORE_DIRS and not d.startswith(".")]
        
        # インデントレベルの計算
        level = root.replace(root_path, "").count(os.sep)
        indent = " " * 4 * level
        
        # フォルダ名の追加
        folder_name = os.path.basename(root)
        if level == 0:
            output.append(f"{folder_name}/ (Root)")
        else:
            output.append(f"{indent}{folder_name}/")
            
        # ファイル名の追加
        subindent = " " * 4 * (level + 1)
        for f in files:
            # 隠しファイル（.DS_Storeなど）は除外
            if not f.startswith("."):
                output.append(f"{subindent}{f}")
                
    return "\n".join(output)

@mcp.prompt()
def generate_readme_prompt(path: str) -> str:
    """README作成のためのプロンプトテンプレート"""
    os_info = platform.platform()
    return f"""
以下の手順でREADME.mdを作成してください：

1. まず、ツール 'get_directory_structure' を使用して、パス '{path}' のディレクトリ構造を把握してください。
2. その構造からプロジェクトの目的や構成を推測してください。
3. 推測に基づき、Markdown形式でREADMEを作成してください。

実行環境OS: {os_info}
"""

if __name__ == "__main__":
    mcp.run()