def calculate_simple_interest(principal, annual_rate, days, tax_rate=0.1750):
    """
    Basit faiz hesabı yapar.

    Parametreler:
    - principal: Anapara (örneğin 10_000)
    - annual_rate: Yıllık faiz oranı, yüzde cinsinden (örneğin 43)
    - days: Vade süresi, gün cinsinden (örneğin 32)
    - tax_rate: Stopaj/vergi oranı (örneğin 0.05 → %5)

    Dönüş:
    - Brüt faiz
    - Net faiz (vergi sonrası)
    - Toplam net tutar
    """

    gross_interest = (principal * annual_rate * days) / 36500
    net_interest = gross_interest * (1 - tax_rate)
    total_amount = principal + net_interest

    return {
        "gross_interest": round(gross_interest, 2),
        "net_interest": round(net_interest, 2),
        "total_net": round(total_amount, 2)
    }


def calculate_compound_interest(principal, annual_rate, days, tax_rate=0.1750):
    """
    Günlük bileşik faiz hesabı yapar.

    Parametreler:
    - principal: Anapara (örneğin 10_000)
    - annual_rate: Yıllık faiz oranı, yüzde cinsinden (örneğin 43)
    - days: Gün sayısı (örneğin 32)
    - tax_rate: Vergi oranı (örneğin 0.05 → %5)

    Dönüş:
    - Brüt faiz
    - Net faiz (vergi sonrası)
    - Toplam net tutar
    """
    daily_rate = annual_rate / 100 / 365
    total_amount = principal * (1 + daily_rate) ** days
    gross_interest = total_amount - principal
    net_interest = gross_interest * (1 - tax_rate)
    net_total = principal + net_interest

    return {
        "gross_interest": round(gross_interest, 2),
        "net_interest": round(net_interest, 2),
        "total_net": round(net_total, 2)
    }
