import os
import subprocess

def test_app_runs():
    # Load config
    with open("/app/config.txt") as f:
        for line in f:
            if line.strip():
                key, val = line.strip().split("=")
                os.environ[key] = val

    result = subprocess.run(["python", "/app/app.py"], capture_output=True, text=True)
    assert "Server running on port 8000" in result.stdout

def test_wrong_port_fails():
    os.environ["PORT"] = "5000"
    try:
        subprocess.run(["python", "/app/app.py"], check=True)
    except subprocess.CalledProcessError:
        pass  # Expected failure
    else:
        assert False, "App should fail with wrong port"
