from django.shortcuts import render
import os
import joblib
import pandas as pd
Direct = os.path.dirname(__file__)

Model = joblib.load(
    os.path.join(Direct, "models", "PricePredictionModel.pkl")
)
Encoder = joblib.load(
    os.path.join(Direct, "models", "Address_encoder.pkl")
)
Columns = joblib.load(
    os.path.join(Direct, "models", "columns.pkl")
)
def predict_price(request):

    addresses = Encoder.categories_[0]

    if request.method == "POST":

        Area = int(request.POST["area"])
        Room = int(request.POST["room"])
        Parking = bool(request.POST.get("parking"))
        Warehouse = bool(request.POST.get("warehouse"))
        Elevator = bool(request.POST.get("elevator"))

        address = request.POST["address"]       
        Encoded = Encoder.transform([[address]])

        PP = pd.DataFrame(
            Encoded,
            columns=Encoder.get_feature_names_out(["Address"])
        )
        PP["Area"] = Area
        PP["Room"] = Room
        PP["Parking"] = Parking
        PP["Warehouse"] = Warehouse
        PP["Elevator"] = Elevator
        PP = PP.reindex(columns=Columns, fill_value=0)
        prediction = Model.predict(PP)[0]
        prediction_toman = prediction * 193700

        return render(
            request,
            "prediction/index.html",
            {
                "prediction_usd": f'{prediction:,.2f}',
                "prediction_toman": f'{prediction_toman:,.0f}',
                "addresses": addresses,
            }
        )
    return render(
        request,
        "prediction/index.html",
        {
            "addresses": addresses,
        }
    )
