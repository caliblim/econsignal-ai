class EconomicSeries:

    def __init__(self, series_id, df):
        self.series_id = series_id
        self.df = df

    def average(self):
        return self.df[self.series_id].mean()

    def maximum(self):
        return self.df[self.series_id].max()

    def minimum(self):
        return self.df[self.series_id].min()

    def latest(self):
        return self.df[self.series_id].iloc[-1]