try {
    const response = await fetch('/process_frame', {
      method: 'POST',
      headers: {
        'Content-Type': 'application/json',
      },
      body: JSON.stringify({ frame: frameData }),
    });
  
    const data = await response.json();
    if (data.name) {
      processedImage.src = 'data:image/jpeg;base64,' + data.processed_frame;
      
      // Call the gritting function here
      gritting(data.name, data.Type);
    }
  } catch (error) {
    console.error('Error sending frame:', error);
  }
  