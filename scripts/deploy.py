#!/usr/bin/env python3
# Uso: ./deploy.py <deployment> <imagem> <namespace>

import argparse
import subprocess
import sys

# Coleta parâmetros da linha de comando
p = argparse.ArgumentParser()
p.add_argument("deployment")
p.add_argument("image")
p.add_argument("namespace")
args = p.parse_args()

# Atualiza a imagem do Deployment
subprocess.run(["kubectl", "set", "image", f"deployment/{args.deployment}", f"{args.deployment}={args.image}", "-n", args.namespace])

# Aguarda o rollout
ok = subprocess.run(["kubectl", "rollout", "status", f"deployment/{args.deployment}", "--timeout=120s", "-n", args.namespace]).returncode == 0

# Sucesso
if ok:
    print("\nDeploy realizado com sucesso!")
    sys.exit(0)

# Rollback se falhar ou estourar o timeout
print("\nDeploy falhou! Revertendo...")
subprocess.run(["kubectl", "rollout", "undo", f"deployment/{args.deployment}", "-n", args.namespace])
sys.exit(1)