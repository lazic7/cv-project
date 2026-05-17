# Detekcija i brojanje kovanica pomoću Houghove transformacije

Projekt demonstrira detekciju kružnih objekata na slikama kovanica pomoću OpenCV funkcije `cv2.HoughCircles` i metode `cv2.HOUGH_GRADIENT`.

## Pokretanje

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python index.py
```

Skripta trenutno koristi sliku `images/connected_coins.jpg` i sprema rezultate u folder `results/connected_coins`.

## Struktura

- `index.py` - glavni primjer detekcije krugova
- `canny.py` - pomoćna skripta za vizualnu provjeru Canny rubova
- `images/` - ulazne slike korištene u eksperimentima
- `results/` - generirani rezultati, ignorirani u Gitu
