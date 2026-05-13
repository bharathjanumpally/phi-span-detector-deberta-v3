from __future__ import annotations

from pathlib import Path

from huggingface_hub import snapshot_download


MODEL_ID = "bharathjanumpally/phi-span-detector-deberta-v3"
TARGET_DIR = Path("artifacts/phi-span-detector-deberta-v3")


def main() -> None:
    TARGET_DIR.mkdir(parents=True, exist_ok=True)
    local_path = snapshot_download(
        repo_id=MODEL_ID,
        local_dir=str(TARGET_DIR),
        local_dir_use_symlinks=False,
    )
    print(f"Downloaded model snapshot to {local_path}")


if __name__ == "__main__":
    main()
