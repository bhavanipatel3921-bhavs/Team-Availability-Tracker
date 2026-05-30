function updateStatus(userId, available){

    fetch(`/update/${userId}`,{
        method:'POST',
        headers:{
            'Content-Type':'application/json'
        },
        body:JSON.stringify({
            available:available
        })
    })

    .then(response=>response.json())

    .then(data=>{

        const status =
        document.getElementById(`status${userId}`);

        if(available){
            status.innerHTML = "Available ✅";
        }
        else{
            status.innerHTML = "Not Available ❌";
        }

    });

}