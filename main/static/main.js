console.log("Sanity check!");

let stripe;
fetch("/config/")
  .then(res => res.json())
  .then(data => {
    stripe = Stripe(data.publicKey);

    document.addEventListener("click", (e) => {
      const btn = e.target.closest(".buy-now");
      if (!btn) return;

      const orderId = btn.dataset.orderId;
      if (!orderId) {
        console.error("No order ID on button");
        return;
      }

      fetch(`/create-checkout-session/?order_id=${orderId}`)
        .then(res => res.json())
        .then(session => {
          if (session.error) {
            console.error("Session creation failed:", session.error);
            return;
          }
          return stripe.redirectToCheckout({ sessionId: session.sessionId });
        })
        .then(result => {
          if (result && result.error) {
            console.error("Stripe redirect error:", result.error.message);
          }
        })
        .catch(err => {
          console.error("Checkout flow error:", err);
        });
    });
  })
  .catch(err => {
    console.error("Failed to fetch config:", err);
  });



// console.log("Sanity check!");

// // Get Stripe publishable key
// fetch("/config/")
// .then((result) => { return result.json(); })
// .then((data) => {
//   // Initialize Stripe.js
//   const stripe = Stripe(data.publicKey);
//   // new
//   // Event handler
//   document.querySelector("#submitBtn").addEventListener("click", () => {
//     // Get Checkout Session ID
//     fetch("/create-checkout-session/")
//     .then((result) => { return result.json(); })
//     .then((data) => {
//       console.log(data);
//       // Redirect to Stripe Checkout
//       return stripe.redirectToCheckout({sessionId: data.sessionId})
//     })
//     .then((res) => {
//       console.log(res);
//     });
//   });
// });