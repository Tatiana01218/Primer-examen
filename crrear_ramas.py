import subprocess

def run_command(command):
    """Ejecuta un comando en la terminal y muestra su salida."""
    result = subprocess.run(command, shell=True, text=True, capture_output=True)
    if result.returncode != 0:
        print(f"❌ Error ejecutando: {command}\n{result.stderr}")
    else:
        print(f"✅ Ejecutado: {command}")
    return result.stdout.strip()

# 1️⃣ Inicializar Git si no está inicializado
run_command("git rev-parse --is-inside-work-tree || git init")

# 2️⃣ Configurar usuario si no existe (evita fallos en commit)
run_command('git config user.name "TuNombre"')
run_command('git config user.email "tuemail@example.com"')

# 3️⃣ Hacer commit inicial si no hay ninguno
branches = run_command("git branch")
if not branches:
    run_command("git add .")
    run_command('git commit -m "Commit inicial con mi trabajo"')

# 4️⃣ Detectar rama principal (main o master)
current_branch = run_command("git branch --show-current")
if current_branch not in ["main", "master"]:
    run_command("git branch -M main")
    current_branch = "main"

# 5️⃣ Crear ramas y hacer commit vacío en cada una
ramas = ["ejercicio8", "ejercicio9", "ejercicio10"]

for rama in ramas:
    run_command(f"git checkout {current_branch}")
    run_command(f"git branch {rama} || echo 'Rama {rama} ya existe'")
    run_command(f"git checkout {rama}")
    run_command(f'git commit --allow-empty -m "Inicio de {rama}"')

# 6️⃣ Volver a la rama principal
run_command(f"git checkout {current_branch}")

print("\n🎯 Proceso completado. Ramas creadas:", ramas)

