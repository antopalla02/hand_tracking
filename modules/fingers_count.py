import math

from config.config import FINGERS, FINGERS_RATIO_THRESHOLD, THUMB_REACH_THRESHOLD


def dist_3d(p, q):
    return math.dist((p.x, p.y, p.z), (q.x, q.y, q.z))


def get_hand_size(hand):
    return dist_3d(hand[0], hand[5])


def count_extended_tips(hand, tip_ref_pairs, threshold, hand_size):
    count = 0
    for tip_idx, ref_idx in tip_ref_pairs:
        ratio = dist_3d(hand[tip_idx], hand[ref_idx]) / hand_size
        if ratio >= threshold:
            count += 1
    return count


def thumb_reach_ratio(hand):
    ip_dist = dist_3d(hand[3], hand[17])
    if ip_dist == 0:
        return 0.0
    return dist_3d(hand[4], hand[17]) / ip_dist


def count_raised_fingers(hand):
    hand_size = get_hand_size(hand)
    if hand_size == 0:
        return 0
    thumb_raised = 1 if thumb_reach_ratio(hand) >= THUMB_REACH_THRESHOLD else 0
    other_fingers_raised = count_extended_tips(hand, FINGERS, FINGERS_RATIO_THRESHOLD, hand_size)
    return thumb_raised + other_fingers_raised
