### Comandos

#### Wheel → rebuild de dev + swap

- `python tools/build_replication_fork.py --builder build --output dist/dev`
- `copy dist\dev\true_level_replication-0.10.4-py3-none-any.whl wheels\`  
  **Reconstruye el wheel de desarrollo. Después, copy sustituye ese wheel dentro de wheels/. No reconstruye automáticamente el ZIP de la extensión.**

#### Aplicar parches

- `git apply patches\*\*\*.patch`  
  **Aplica parches que estan dentro de la carpeta patches\***

#### Arnés

- `mkdir docs\logs\fase1b -Force`
- `& "C:\Program Files\Blender Foundation\Blender 5.2\blender.exe" --background --factory-startup --python tests/test_fase1b.py 2>&1 | Tee-Object -FilePath docs\logs\fase1b\p1b-01-02.log`
- `& "C:\Program Files\Blender Foundation\Blender 5.2\blender.exe" --background --factory-startup --python tests/test_live_sync.py 2>&1 | Tee-Object -FilePath docs\logs\fase1b\p1b-01-02-regresion.log`  
  **No sé.**

### Actualizar la extension instalable

- `& "C:\Program Files\Blender Foundation\Blender 5.2\blender.exe" --factory-startup --command extension build`  
  **Reconstruir el ZIP, porque los arneses ya pasaron y queremos probar la UI real con la puerta local.**
