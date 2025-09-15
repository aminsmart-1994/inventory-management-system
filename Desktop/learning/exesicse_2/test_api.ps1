# test_api.ps1
Write-Host "Starting API tests..." -ForegroundColor Green
Write-Host "======================" -ForegroundColor Yellow

# Test 1: Basic connection
Write-Host "Test 1: Basic connection" -ForegroundColor Cyan
try {
    $response = Invoke-WebRequest -Uri "http://127.0.0.1:8001/" -Method Get
    Write-Host "✓ Status: $($response.StatusCode)" -ForegroundColor Green
    $response.Content | ConvertFrom-Json | Format-Table
}
catch {
    Write-Host "✗ Failed: $($_.Exception.Message)" -ForegroundColor Red
}

# Test 2: Create product
Write-Host "`nTest 2: Create product" -ForegroundColor Cyan
try {
    $body = @{
        name = "لپ‌تاپ ایسوس"
        description = "لپ‌تاپ گیمینگ 16GB RAM"
        price = 15000000
    } | ConvertTo-Json
    
    $response = Invoke-WebRequest -Uri "http://127.0.0.1:8001/products" -Method Post -Body $body -ContentType "application/json"
    Write-Host "✓ Status: $($response.StatusCode)" -ForegroundColor Green
    $product = $response.Content | ConvertFrom-Json
    $product | Format-Table
    $productId = $product.id
}
catch {
    Write-Host "✗ Failed: $($_.Exception.Message)" -ForegroundColor Red
    $productId = 1
}

# Test 3: Get all products
Write-Host "`nTest 3: Get all products" -ForegroundColor Cyan
try {
    $response = Invoke-WebRequest -Uri "http://127.0.0.1:8001/products" -Method Get
    Write-Host "✓ Status: $($response.StatusCode)" -ForegroundColor Green
    $products = $response.Content | ConvertFrom-Json
    $products | Format-Table
}
catch {
    Write-Host "✗ Failed: $($_.Exception.Message)" -ForegroundColor Red
}

# Test 4: Get specific product
Write-Host "`nTest 4: Get product $productId" -ForegroundColor Cyan
try {
    $response = Invoke-WebRequest -Uri "http://127.0.0.1:8001/products/$productId" -Method Get
    Write-Host "✓ Status: $($response.StatusCode)" -ForegroundColor Green
    $response.Content | ConvertFrom-Json | Format-Table
}
catch {
    Write-Host "✗ Failed: $($_.Exception.Message)" -ForegroundColor Red
}

# Test 5: Update inventory
Write-Host "`nTest 5: Update inventory" -ForegroundColor Cyan
try {
    $inventoryBody = @{
        quantity = 50
    } | ConvertTo-Json
    
    $response = Invoke-WebRequest -Uri "http://127.0.0.1:8001/inventory/$productId/stock" -Method Patch -Body $inventoryBody -ContentType "application/json"
    Write-Host "✓ Status: $($response.StatusCode)" -ForegroundColor Green
    $response.Content | ConvertFrom-Json | Format-Table
}
catch {
    Write-Host "✗ Failed: $($_.Exception.Message)" -ForegroundColor Red
}

Write-Host "`n======================" -ForegroundColor Yellow
Write-Host "Testing completed!" -ForegroundColor Green