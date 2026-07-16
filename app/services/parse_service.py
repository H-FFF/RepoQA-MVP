from pathlib import Path


# 支持的代码文件类型
ALLOWED_SUFFIXES = {
    ".py",
    ".md",
    ".txt",
    ".json",

    # C/C++
    ".c",
    ".cpp",
    ".h",
    ".hpp",

    # Java
    ".java",

    # Web
    ".js",
    ".ts",
    ".html",
    ".css"
}


# 不需要扫描的目录
SKIP_DIRS = {
    ".git",
    "__pycache__",
    ".venv",
    "node_modules",

    # Visual Studio 编译目录
    "x64",
    "x86",
    "Debug",
    "Release",

    # 常见构建目录
    "build",
    "dist",
}


def read_file_content(path: Path) -> str:
    """
    读取文件内容
    支持 UTF-8 / GBK / GB2312 / UTF-16
    """

    encodings = [
        "utf-8",
        "gbk",
        "gb2312",
        "utf-16"
    ]

    for encoding in encodings:
        try:
            return path.read_text(
                encoding=encoding
            )
        except Exception:
            continue

    return ""


def scan_repo(repo_path: str) -> dict:
    """
    扫描代码仓库

    返回:
    {
        file_count: 文件数量,
        files:[
            {
                path,
                suffix,
                content
            }
        ]
    }
    """

    root = Path(repo_path)

    files = []

    if not root.exists():
        return {
            "file_count": 0,
            "files": []
        }


    for path in root.rglob("*"):

        # 非文件跳过
        if not path.is_file():
            continue


        # 跳过目录
        if any(
            part in SKIP_DIRS
            for part in path.parts
        ):
            continue


        # 后缀过滤
        if path.suffix.lower() not in ALLOWED_SUFFIXES:
            continue


        content = read_file_content(path)


        # 空文件跳过
        if not content.strip():
            continue


        files.append(
            {
                "path": str(
                    path.relative_to(root)
                ).replace("\\", "/"),

                "suffix": path.suffix.lower(),

                "content": content
            }
        )


    return {
        "file_count": len(files),
        "files": files
    }