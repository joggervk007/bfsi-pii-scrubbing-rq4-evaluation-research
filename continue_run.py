import subprocess,sys,time
from pathlib import Path
root=Path(__file__).resolve().parent
work=root/'work_full'
previous=-1
while True:
 count=len(list((work/'responses').rglob('*.json')))
 ready=sum(all((p/(route+'.json')).exists() for route in ('original','sdp','presidio','parser','ocr_llm')) for p in (work/'ocr').glob('*/*') if p.is_dir())
 print(f'Progress: {count}/1600 responses, {ready}/200 documents OCR processed',flush=True)
 if count>=1600:
  subprocess.run([sys.executable,str(root/'rq4.py'),'score'],check=True)
  break
 if ready==200 and count==previous:
  print('No progress after complete OCR. Review last_session.json and retry.',flush=True)
  break
 previous=count
 subprocess.run([sys.executable,str(root/'rq4.py'),'run'],check=True)
 time.sleep(10)
