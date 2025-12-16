### README Generator MCP Server
このプロジェクトは、Model Context Protocol (MCP) を使用して、指定されたローカルディレクトリの構造を読み取り、AI（Claudeなど）にREADME.mdの執筆を依頼するためのサーバー実装です。勉強用です。

#### 機能
ディレクトリ構造の取得 (get_directory_structure):

指定されたパス以下のファイル・フォルダ構造をツリー形式のテキストで返します。

開発に不要なディレクトリ（.git, node_modules, __pycache__, .venv など）や隠しファイルを自動的に除外します。除外ファイルは調整してください。


#### プロンプトテンプレート (generate_readme_prompt):

ディレクトリ構造に基づき、プロジェクトの概要を推測してREADMEを作成するための指示プロンプトを提供します。

#### 前提条件
Python 3.10 以上

Claude Desktop App (またはその他のMCPクライアント)

#### インストール手順
リポジトリのクローン（またはコードの配置） 任意のディレクトリに main.py を配置します。

仮想環境の作成と依存関係のインストール

```bash
# 仮想環境の作成
python -m venv .venv

pip -r requirements.txt

# 仮想環境の有効化
# Windows:
.venv\Scripts\activate
# macOS/Linux:
source .venv/bin/activate

# MCP SDKのインストール
pip install mcp
```


### 使い方
Claude Desktopを再起動します。

以下のように指示を出します。

「(対象のフォルダパス) のREADMEを作って」

または、具体的に指示します。

「ツールを使って「プロジェクト名」の構造を確認し、その内容に沿ったREADME.mdを書いてください」

除外されるディレクトリ
以下のディレクトリやファイルは、構造取得時に無視されます。好みに合わせて調整してください。

```bash
.git

__pycache__

node_modules

.venv, venv

dist

build
```
