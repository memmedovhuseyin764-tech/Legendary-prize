"""Tests for the Sponsorship Program

This module contains tests to verify the sponsorship program functionality.
"""

from sponsorship_program import (
    SponsorshipProgram, UserTier, SponsorshipStatus
)


def test_user_registration():
    """Test user registration"""
    program = SponsorshipProgram()
    
    user = program.register_user(
        user_id="user1",
        username="john_doe",
        income_tier=UserTier.LOW_INCOME,
        email="john@example.com"
    )
    
    assert user.user_id == "user1"
    assert user.username == "john_doe"
    assert user.is_eligible_for_sponsorship() == True
    print("✓ User registration test passed")


def test_sponsor_registration():
    """Test sponsor registration"""
    program = SponsorshipProgram()
    
    sponsor = program.register_sponsor(
        sponsor_id="sponsor1",
        username="generous_user",
        email="sponsor@example.com",
        sponsorship_budget=1000.0
    )
    
    assert sponsor.sponsor_id == "sponsor1"
    assert sponsor.get_available_budget() == 1000.0
    print("✓ Sponsor registration test passed")


def test_sponsorship_request_creation():
    """Test sponsorship request creation"""
    program = SponsorshipProgram()
    
    # Register user
    program.register_user(
        user_id="user1",
        username="john_doe",
        income_tier=UserTier.LOW_INCOME,
        email="john@example.com"
    )
    
    # Create request
    request = program.create_sponsorship_request(
        user_id="user1",
        prize_name="Legendary Dragon Sword",
        prize_cost=500.0,
        reason="I love games but can't afford premium items"
    )
    
    assert request is not None
    assert request.status == SponsorshipStatus.PENDING
    assert request.prize_name == "Legendary Dragon Sword"
    print("✓ Sponsorship request creation test passed")


def test_sponsorship_workflow():
    """Test complete sponsorship workflow"""
    program = SponsorshipProgram()
    
    # Register user
    program.register_user(
        user_id="user1",
        username="john_doe",
        income_tier=UserTier.LOW_INCOME,
        email="john@example.com"
    )
    
    # Register sponsor
    program.register_sponsor(
        sponsor_id="sponsor1",
        username="generous_user",
        email="sponsor@example.com",
        sponsorship_budget=1000.0
    )
    
    # Create request
    request = program.create_sponsorship_request(
        user_id="user1",
        prize_name="Legendary Dragon Sword",
        prize_cost=500.0,
        reason="I love games but can't afford premium items"
    )
    
    # Approve request
    approved = program.approve_request(request.request_id, "sponsor1")
    assert approved == True
    assert request.status == SponsorshipStatus.APPROVED
    
    # Activate sponsorship
    activated = program.activate_sponsorship(request.request_id)
    assert activated == True
    assert request.status == SponsorshipStatus.ACTIVE
    
    # Complete sponsorship
    completed = program.complete_sponsorship(request.request_id)
    assert completed == True
    assert request.status == SponsorshipStatus.COMPLETED
    
    print("✓ Complete sponsorship workflow test passed")


def test_statistics():
    """Test program statistics"""
    program = SponsorshipProgram()
    
    # Register users and sponsors
    program.register_user(
        user_id="user1",
        username="john_doe",
        income_tier=UserTier.LOW_INCOME,
        email="john@example.com"
    )
    
    program.register_sponsor(
        sponsor_id="sponsor1",
        username="generous_user",
        email="sponsor@example.com",
        sponsorship_budget=1000.0
    )
    
    # Create and complete a request
    request = program.create_sponsorship_request(
        user_id="user1",
        prize_name="Legendary Dragon Sword",
        prize_cost=500.0,
        reason="I love games but can't afford premium items"
    )
    
    program.approve_request(request.request_id, "sponsor1")
    program.activate_sponsorship(request.request_id)
    program.complete_sponsorship(request.request_id)
    
    # Get statistics
    stats = program.get_statistics()
    
    assert stats["total_requests"] == 1
    assert stats["completed_requests"] == 1
    assert stats["total_amount_sponsored"] == 500.0
    assert stats["total_users"] == 1
    assert stats["total_sponsors"] == 1
    
    print("✓ Statistics test passed")
    print(f"  Statistics: {stats}")


if __name__ == "__main__":
    print("Running sponsorship program tests...\n")
    
    test_user_registration()
    test_sponsor_registration()
    test_sponsorship_request_creation()
    test_sponsorship_workflow()
    test_statistics()
    
    print("\n✓ All tests passed successfully!")
