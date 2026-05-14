def compare_tracks(track_a, track_b):
    if track_a["score"] > track_b["score"]:
        return f"🏆 Track A is more commercially viable by {track_a['score'] - track_b['score']:.1f} points"
    elif track_b["score"] > track_a["score"]:
        return f"🏆 Track B is more commercially viable by {track_b['score'] - track_a['score']:.1f} points"
    else:
        return "⚖️ Both tracks have similar commercial potential"