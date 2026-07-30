import pandas as pd, numpy as np
np.random.seed(42)
rows = 200
data=[]
for _ in range(rows):
    sleep=np.random.randint(3,10)
    mood=np.random.randint(1,11)
    energy=np.random.randint(1,11)
    stress=np.random.randint(1,11)
    support=np.random.randint(1,6)
    risk=(0.4*(mood/10)+0.3*(stress/10)+0.2*(energy/10)-0.2*(sleep/10)-0.1*(support/5))
    risk=max(0,min(1,risk))
    data.append([sleep,mood,energy,stress,support,round(risk*10,2)])
df=pd.DataFrame(data,columns=["sleep_hours","mood_swings","energy_variation","stress_level","social_support","fuzzy_risk_score"])
df.to_csv("data/bipolar_fuzzy_data.csv",index=False)
print("✅ bipolar_fuzzy_data.csv created!")
