from fastapi import FastAPI
from pydantic import BaseModel
from typing import List
from .health import Health
from .data import load_records, save_records

app = FastAPI()

class RecordIn(BaseModel):
	name: str
	weight_kg: float
	height_m: float

class RecordOut(BaseModel):
	name: str
	weight_kg: float
	height_m: float
	bmi: float
	category: str
	ideal_weight: float
	

@app.get("/")
def health_check():
	return {"status": "ok", "app": "Health API"}
		
@app.get("/records", response_model=List[RecordOut])
def get_records():
    records = load_records()
    result = []
    for r in records:
        result.append({
            "name": r.name,
            "weight_kg": r.weight_kg,
            "height_m": r.height_m,
            "bmi": r.bmi,
            "category": r.get_category(),
            "ideal_weight": r.get_ideal_weight()
        })
    return result

@app.post("/records", response_model=RecordOut, status_code=201)
def create_record(record: RecordIn):
	new_record  = Health(record.name,record.weight_kg,record.height_m)
	records = load_records()
	records.append(new_record)
	save_records(records)
	return { 
		"name": new_record.name,
		"weight_kg": new_record.weight_kg,
		"height_m": new_record.height_m,
		"bmi": new_record.bmi,
		"category": new_record.get_category(),
		"ideal_weight": new_record.get_ideal_weight()
	
	}
