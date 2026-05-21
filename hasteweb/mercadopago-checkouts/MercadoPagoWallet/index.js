import React, { useEffect, useState } from 'react'
import { initMercadoPago } from '@mercadopago/sdk-react'

const MercadoPagoWallet = () => {
    const [preferenceId, setPreferenceId] = useState(null)
    const publicKey = "APP_USR-11bfebf8-2c6c-4840-9f8b-d937d642e9c0"
    const createPreferenceIdEndpoint = ""

    useEffect(() => {
      if(!window.MercadoPago){
        initMercadoPago(publicKey, {locale: "es-CL"});
      } else {
        console.log("Ya se inicializo")
      }
    }, []);
    
    const createPreferenceIdFromAPI = async () => {
        const response = await axios.post(createPreferenceIdEndpoint, {
            title: "Test",
            unit_price: 999,
            quantity: 10,
        }, { headers: {
            "Content-Type": "application/json",
        },
      }
    )

    if(response){
        console.log(response.data)
        // setPreferenceId(response.data.preferenceId)
    }

  };

  return 
    <div>
        <button onClick={createPreferenceIdFromAPI}>
            Pagar con MercadoPago
        </button>
    </div>;

};

export default MercadoPagoWallet
