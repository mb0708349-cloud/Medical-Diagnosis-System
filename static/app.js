async function predictDisease(){


const symptoms =
    document.getElementById("symptoms").value;

const result =
    document.getElementById("result");

result.innerHTML = "Analyzing...";

try{

    const response = await fetch("/predict",{
        method:"POST",
        headers:{
            "Content-Type":"application/json"
        },
        body:JSON.stringify({
            symptoms:symptoms
        })
    });

    const data = await response.json();

    result.innerHTML = `

<div class="result-card">

<div class="disease-box">
    <h2>🩺 ${data.predicted_disease}</h2>
</div>

<div class="info-box medicine">

    <h4>💊 Recommended Medicine</h4>

    <p>${data.recommended_medicine}</p>

</div>

<div class="info-box advice">

    <h4>📋 Medical Advice</h4>

    <p>${data.advice}</p>

</div>


</div>
`;


}catch(error){

    result.innerHTML =
        "Prediction failed.";

    console.error(error);
}


}

