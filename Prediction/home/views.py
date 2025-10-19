from django.shortcuts import render
from django.http import HttpResponse

def index(request):
    return render(request, 'index.html')

def submit(request):
    import pandas as pd
    df=pd.read_csv('/Users/gchakri/Desktop/Django/Prediction/cardio_train.csv',sep=';')
    x=df.iloc[:,1:12]
    y=df.iloc[:,12]
    from sklearn.model_selection import train_test_split
    xtrain,xtest,ytrain,ytest=train_test_split(x,y,train_size=0.8)

    from sklearn.ensemble import RandomForestClassifier
    rfc_model=RandomForestClassifier(n_estimators=100)
    rfc_model.fit(xtrain,ytrain)

    if request.method == "POST":
        age = request.POST.get('age')
        gender = request.POST.get('gender')
        height = request.POST.get('height')
        weight = request.POST.get('weight')
        ap_hi = request.POST.get('ap_hi')
        ap_lo = request.POST.get('ap_lo')
        cholesterol = request.POST.get('cholesterol')
        gluc = request.POST.get('gluc')
        smoke = request.POST.get('smoke')
        alco = request.POST.get('alco')
        active = request.POST.get('active')
    
        data={
        'age':[age],
        'gender':[gender],
        'height':[height],
        'weight':[weight],
        'ap_hi':[ap_hi],
        'ap_lo':[ap_lo],
        'cholesterol':[cholesterol],
        'gluc':[gluc],
        'smoke':[smoke],
        'alco':[alco],
        'active':[active]
        }
        d=pd.DataFrame(data)
        pred=rfc_model.predict(d)
        if pred==1:
            return render(request,'positive_result.html')
        else :
            return render(request,'negative_result.html')
        # You can also return a response page
        return HttpResponse(f"<h2>Thanks Sir! Have a nice day.</h2>")
    else:
        return HttpResponse("Invalid Request")
