document.addEventListener('DOMContentLoaded', () => {
    // Production API root matching your backend environment
    const API_BASE_URL = 'http://localhost:8000/api/v1';
    let activeBookingId = null;
  
    const packageSelect = document.getElementById('package');
    const guestsSelect = document.getElementById('guests');
    const estimatedTotalEl = document.getElementById('estimated-total');
    const rsvpForm = document.getElementById('rsvp-form');
    const paymentModal = document.getElementById('payment-modal');
    const receiptModal = document.getElementById('receipt-modal');
  
    // --- UI Module: Client-Side Price Preview ---
    function updatePricePreview() {
      const selectedOption = packageSelect.options[packageSelect.selectedIndex];
      const basePrice = parseInt(selectedOption.getAttribute('data-price'), 10);
      const guests = parseInt(guestsSelect.value, 10);
      
      const total = packageSelect.value === 'General Admission' ? basePrice * guests : basePrice;
      estimatedTotalEl.textContent = `₱${total.toLocaleString()}`;
    }
  
    packageSelect.addEventListener('change', updatePricePreview);
    guestsSelect.addEventListener('change', updatePricePreview);
  
    // --- API Module: Step 1 Initiation ---
    rsvpForm.addEventListener('submit', async (e) => {
      e.preventDefault();
  
      const payload = {
        full_name: document.getElementById('fullname').value.trim(),
        email: document.getElementById('email').value.trim(),
        phone: document.getElementById('phone').value.trim(),
        instagram: document.getElementById('instagram').value.trim(),
        package_type: packageSelect.value,
        guest_count: parseInt(guestsSelect.value, 10)
      };
  
      try {
        const response = await fetch(`${API_BASE_URL}/bookings/initiate`, {
          method: 'POST',
          headers: { 'Content-Type': 'application/json' },
          body: JSON.stringify(payload)
        });
  
        if (!response.ok) {
          const errorData = await response.json();
          throw new Error(errorData.detail || 'Failed to initialize booking.');
        }
  
        const data = await response.json();
        activeBookingId = data.id;
  
        // Populate summary modal before showing
        document.getElementById('summary-name').textContent = data.full_name;
        document.getElementById('summary-package').textContent = data.package_type;
        document.getElementById('summary-guests').textContent = `${data.guest_count} PAX`;
        document.getElementById('summary-total').textContent = `₱${data.total_amount.toLocaleString()}`;
  
        paymentModal.classList.remove('hidden');
        document.body.classList.add('modal-active');
      } catch (err) {
        alert(`Reservation Error: ${err.message}`);
      }
    });
  
    // --- API Module: Step 2 Payment Confirmation Simulation ---
    document.getElementById('pay-button').addEventListener('click', async () => {
      const paymentPhone = document.getElementById('payment-phone').value.trim();
      if (!paymentPhone) return alert('Please enter a valid GCash/Maya number.');
  
      const payBtn = document.getElementById('pay-button');
      payBtn.textContent = 'VERIFYING WITH SUPABASE...';
      payBtn.disabled = true;
  
      try {
        // Transition status to confirmed; triggers Postgres automatic ticket generator
        const response = await fetch(`${API_BASE_URL}/bookings/${activeBookingId}/status`, {
          method: 'PATCH',
          headers: { 'Content-Type': 'application/json' },
          body: JSON.stringify({ status: 'confirmed' })
        });
  
        if (!response.ok) throw new Error('Authorization failed.');
  
        const confirmedData = await response.json();
  
        // Render Boarding Pass UI
        document.getElementById('ticket-name').textContent = confirmedData.full_name;
        document.getElementById('ticket-package').textContent = confirmedData.package_type;
        document.getElementById('ticket-guests').textContent = `${confirmedData.guest_count} PAX`;
        document.getElementById('ticket-code').textContent = confirmedData.ticket_code;
  
        paymentModal.classList.add('hidden');
        receiptModal.classList.remove('hidden');
      } catch (err) {
        alert(`Payment Error: ${err.message}`);
      } finally {
        payBtn.textContent = 'AUTHORIZE & PAY NOW';
        payBtn.disabled = false;
      }
    });
  
    // --- UI Module: Modal Closers ---
    document.getElementById('close-modal').addEventListener('click', () => {
      paymentModal.classList.add('hidden');
      document.body.classList.remove('modal-active');
    });
  
    document.getElementById('close-receipt').addEventListener('click', () => {
      receiptModal.classList.add('hidden');
      document.body.classList.remove('modal-active');
      rsvpForm.reset();
      updatePricePreview();
    });
  });