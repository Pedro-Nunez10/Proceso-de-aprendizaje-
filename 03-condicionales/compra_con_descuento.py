
print("Bienvenido a la tienda de descuentos")
compra = float(input("Ingrese el monto de su compra: "))
tiene_membresia = input("¿Tiene membresía? (s/n): ").lower() == 's'

if compra > 0:

    if compra >= 5000:
        descuento = compra * 0.15
    elif 2000 <= compra < 5000:
        descuento = compra * 0.10
    else:
        descuento = 0

    total = compra - descuento


    descuento_adicional = 0
    if tiene_membresia:
        descuento_adicional = total * 0.05
        total = total - descuento_adicional


    descuento_total = descuento + descuento_adicional


    print(f"""
--- RESUMEN DE COMPRA ---
Subtotal:          ${compra:,.2f}
Descuento aplicado: -${descuento_total:,.2f}
-------------------------
Total a pagar:     ${total:,.2f}
""")
else:
    print("No tienes compra")
