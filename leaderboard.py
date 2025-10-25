"""
Leaderboard and score management for Star Wars Trade Route Game
"""

class Leaderboard:
    """Manages high scores"""
    
    def __init__(self, filename="leaderboard.txt", max_scores=10):
        self.filename = filename
        self.max_scores = max_scores
    
    def load_scores(self):
        """Load scores from file"""
        scores = []
        try:
            with open(self.filename, "r") as f:
                for line in f:
                    if line.strip():
                        scores.append(int(line.strip()))
        except FileNotFoundError:
            pass
        return sorted(scores, reverse=True)
    
    def save_score(self, score):
        """Add new score and save top scores to file"""
        scores = self.load_scores()
        scores.append(score)
        scores.sort(reverse=True)
        scores = scores[:self.max_scores]
        
        with open(self.filename, "w") as f:
            for s in scores:
                f.write(f"{s}\n")
    
    def get_top_scores(self, limit=None):
        """Get top scores, optionally limited"""
        scores = self.load_scores()
        if limit:
            return scores[:limit]
        return scores[:self.max_scores]