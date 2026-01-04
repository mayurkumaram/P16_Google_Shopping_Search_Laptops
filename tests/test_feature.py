from pages.feature_page import FeaturePage

def test_p16_google_shopping_search_laptops(page):
    feature = FeaturePage(page)
    feature.open('https://www.google.com/search?tbm=shop')
    feature.search('gaming laptops')
    feature.wait_for_results()
    feature.screenshot('result.png')