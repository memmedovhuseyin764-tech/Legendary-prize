"""Sponsorship Program for Legendary Prizes

This module implements a sponsorship program to help users with limited financial
capacity access legendary prizes through sponsorship opportunities.
"""

from dataclasses import dataclass
from enum import Enum
from datetime import datetime
from typing import List, Optional


class SponsorshipStatus(Enum):
    """Status of a sponsorship request"""
    PENDING = "pending"
    APPROVED = "approved"
    REJECTED = "rejected"
    ACTIVE = "active"
    COMPLETED = "completed"


class UserTier(Enum):
    """User financial tier for sponsorship eligibility"""
    LOW_INCOME = "low_income"
    MODERATE_INCOME = "moderate_income"
    HIGH_INCOME = "high_income"


@dataclass
class User:
    """User class for sponsorship program"""
    user_id: str
    username: str
    income_tier: UserTier
    email: str
    created_at: datetime
    
    def is_eligible_for_sponsorship(self) -> bool:
        """Check if user is eligible for sponsorship"""
        return self.income_tier in [UserTier.LOW_INCOME, UserTier.MODERATE_INCOME]


@dataclass
class Sponsor:
    """Sponsor class - users who donate to help others"""
    sponsor_id: str
    username: str
    email: str
    sponsorship_budget: float  # Monthly budget for sponsoring
    created_at: datetime
    
    def get_available_budget(self) -> float:
        """Get sponsor's available sponsorship budget"""
        return self.sponsorship_budget


@dataclass
class SponsorshipRequest:
    """Sponsorship request from a user"""
    request_id: str
    user_id: str
    prize_name: str
    prize_cost: float
    reason: str  # Why user needs sponsorship
    status: SponsorshipStatus
    created_at: datetime
    assigned_sponsor_id: Optional[str] = None
    completed_at: Optional[datetime] = None
    
    def is_active(self) -> bool:
        """Check if request is currently active"""
        return self.status == SponsorshipStatus.ACTIVE


class SponsorshipProgram:
    """Main sponsorship program manager"""
    
    def __init__(self):
        self.users: dict = {}
        self.sponsors: dict = {}
        self.requests: dict = {}
        self.request_counter = 0
    
    def register_user(self, user_id: str, username: str, income_tier: UserTier, 
                     email: str) -> User:
        """Register a new user in the program"""
        user = User(
            user_id=user_id,
            username=username,
            income_tier=income_tier,
            email=email,
            created_at=datetime.now()
        )
        self.users[user_id] = user
        return user
    
    def register_sponsor(self, sponsor_id: str, username: str, email: str,
                        sponsorship_budget: float) -> Sponsor:
        """Register a new sponsor"""
        sponsor = Sponsor(
            sponsor_id=sponsor_id,
            username=username,
            email=email,
            sponsorship_budget=sponsorship_budget,
            created_at=datetime.now()
        )
        self.sponsors[sponsor_id] = sponsor
        return sponsor
    
    def create_sponsorship_request(self, user_id: str, prize_name: str,
                                  prize_cost: float, reason: str) -> Optional[SponsorshipRequest]:
        """Create a new sponsorship request"""
        if user_id not in self.users:
            print(f"User {user_id} not found")
            return None
        
        user = self.users[user_id]
        
        # Check eligibility
        if not user.is_eligible_for_sponsorship():
            print(f"User {user_id} is not eligible for sponsorship")
            return None
        
        self.request_counter += 1
        request = SponsorshipRequest(
            request_id=f"REQ_{self.request_counter}",
            user_id=user_id,
            prize_name=prize_name,
            prize_cost=prize_cost,
            reason=reason,
            status=SponsorshipStatus.PENDING,
            created_at=datetime.now()
        )
        
        self.requests[request.request_id] = request
        return request
    
    def approve_request(self, request_id: str, sponsor_id: str) -> bool:
        """Approve a sponsorship request and assign sponsor"""
        if request_id not in self.requests:
            print(f"Request {request_id} not found")
            return False
        
        if sponsor_id not in self.sponsors:
            print(f"Sponsor {sponsor_id} not found")
            return False
        
        request = self.requests[request_id]
        sponsor = self.sponsors[sponsor_id]
        
        # Check sponsor's budget
        if sponsor.get_available_budget() < request.prize_cost:
            print(f"Sponsor {sponsor_id} doesn't have enough budget")
            return False
        
        request.status = SponsorshipStatus.APPROVED
        request.assigned_sponsor_id = sponsor_id
        return True
    
    def activate_sponsorship(self, request_id: str) -> bool:
        """Activate an approved sponsorship"""
        if request_id not in self.requests:
            return False
        
        request = self.requests[request_id]
        
        if request.status != SponsorshipStatus.APPROVED:
            return False
        
        request.status = SponsorshipStatus.ACTIVE
        return True
    
    def complete_sponsorship(self, request_id: str) -> bool:
        """Mark sponsorship as completed"""
        if request_id not in self.requests:
            return False
        
        request = self.requests[request_id]
        request.status = SponsorshipStatus.COMPLETED
        request.completed_at = datetime.now()
        return True
    
    def get_pending_requests(self) -> List[SponsorshipRequest]:
        """Get all pending sponsorship requests"""
        return [r for r in self.requests.values() 
                if r.status == SponsorshipStatus.PENDING]
    
    def get_user_requests(self, user_id: str) -> List[SponsorshipRequest]:
        """Get all requests for a specific user"""
        return [r for r in self.requests.values() if r.user_id == user_id]
    
    def get_sponsor_active_sponsorships(self, sponsor_id: str) -> List[SponsorshipRequest]:
        """Get all active sponsorships by a sponsor"""
        return [r for r in self.requests.values() 
                if r.assigned_sponsor_id == sponsor_id and r.is_active()]
    
    def get_statistics(self) -> dict:
        """Get program statistics"""
        total_requests = len(self.requests)
        approved_requests = sum(1 for r in self.requests.values() 
                               if r.status == SponsorshipStatus.APPROVED)
        active_requests = sum(1 for r in self.requests.values() 
                             if r.status == SponsorshipStatus.ACTIVE)
        completed_requests = sum(1 for r in self.requests.values() 
                                if r.status == SponsorshipStatus.COMPLETED)
        total_sponsored = sum(r.prize_cost for r in self.requests.values() 
                             if r.status == SponsorshipStatus.COMPLETED)
        
        return {
            "total_requests": total_requests,
            "approved_requests": approved_requests,
            "active_requests": active_requests,
            "completed_requests": completed_requests,
            "total_amount_sponsored": total_sponsored,
            "total_users": len(self.users),
            "total_sponsors": len(self.sponsors)
        }
