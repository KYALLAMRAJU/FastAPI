from typing import Annotated

# ...existing code...
from fastapi import APIRouter, Depends, HTTPException, Query, status
from sqlalchemy import func, select
from sqlalchemy.ext.asyncio import (
    AsyncSession,  # used to define the type of the database session that will be injected into our API endpoints using FastAPI's dependency injection system. It allows us to work with the database asynchronously, which can improve performance and scalability in web applications.
)
from sqlalchemy.orm import selectinload

import models
from auth import get_current_user_api

# ─── MODELS & SCHEMAS IMPORTS (for defining data structures and response models) ─────
from database import *
from schemas import *
from schemas import wishlist as WishListSchema

router = APIRouter()

# db:Annotated[Session,Depends(get_db)] means that the db parameter is expected to be of type Session, and its value will be provided by the get_db function through FastAPI's dependency injection system. The Annotated type hint is used to indicate that the Session object is being injected as a dependency, allowing us to use it within the create_user function to interact with the database.


def _build_wish_response(new_wish: models.Wish) -> dict:
    """
    Shared helper — converts a flushed (not yet committed) Wish ORM object
    into a dict that matches WishResponse.  Used by both create_wish and
    create_wishes_bulk so the transformation logic lives in one place.
    """
    wish_list_dict = {
        item.name: WishListSchema(item1=item.item1, item2=item.item2, item3=item.item3) for item in new_wish.wish_list
    }
    return {
        "id": new_wish.id,
        "userinfo": UserResponse.model_validate(new_wish.userinfo).model_dump(),
        "astrology_message": new_wish.astrology_message,
        "status": new_wish.status,
        "wish_list": wish_list_dict,
    }


@router.get("", response_model=PaginatedWishResponse)
async def get_wish(
    db: Annotated[AsyncSession, Depends(get_db)],
    current_user: Annotated[models.User, Depends(get_current_user_api)],
    user_id: int | None = None,
    wish_id: int | None = None,
    page: int = Query(default=1, ge=1, description="Page number — starts at 1"),
    page_size: int = Query(default=10, ge=1, le=100, description="Wishes list per page (1–100, default 10)"),
):
    skip = (page - 1) * page_size  # e.g. page=2, page_size=10 → skip=10

    # if wish_id is provided, check permissions (no pagination needed)
    if wish_id is not None:
        result = await db.execute(
            select(models.Wish)
            .options(selectinload(models.Wish.userinfo), selectinload(models.Wish.wish_list))
            .where(models.Wish.id == wish_id)
        )
        wish = result.scalar_one_or_none()
        if not wish:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=f"Wish with id {wish_id} not found.")
        # Only admin or the owner can view this wish
        if not current_user.isadmin and wish.user_id != current_user.id:
            raise HTTPException(status_code=status.HTTP_403_FORBIDDEN, detail="You are not allowed to view this wish.")
        return PaginatedWishResponse(
            data=[WishResponse(**_build_wish_response(wish))],
            pagination=Pagination(
                total_items=1,
                total_pages=1,
                current_page=1,
                page_size=page_size,
                skip=0,
                limit=page_size,
                has_more=False,
            ),
        )

    # If user_id is not provided and not admin, default to current_user.id
    if user_id is None and not current_user.isadmin:
        user_id = current_user.id

    # Calculate total_items for pagination
    if user_id is not None:
        total_items_result = await db.execute(
            select(func.count()).select_from(models.Wish).where(models.Wish.user_id == user_id)
        )
        total_items = total_items_result.scalar_one() or 0
    else:
        # Admin and no user_id: count all wishes
        total_items_result = await db.execute(select(func.count()).select_from(models.Wish))
        total_items = total_items_result.scalar_one() or 0

    # If user_id is provided, check permissions
    if user_id is not None:
        if not current_user.isadmin and user_id != current_user.id:
            raise HTTPException(
                status_code=status.HTTP_403_FORBIDDEN, detail="You are not allowed to view other users' wishes."
            )
        result = await db.execute(
            select(models.Wish)
            .options(selectinload(models.Wish.userinfo), selectinload(models.Wish.wish_list))
            .where(models.Wish.user_id == user_id)
            .order_by(models.Wish.id.desc())
            .offset(skip)
            .limit(page_size)
        )
        wishes = result.scalars().all()
        if not wishes:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=f"No wishes found for user id {user_id}.")
        return PaginatedWishResponse(
            data=[WishResponse(**_build_wish_response(w)) for w in wishes],
            pagination=Pagination(
                total_items=total_items,
                total_pages=(total_items + page_size - 1) // page_size,
                current_page=page,
                page_size=page_size,
                skip=skip,
                limit=page_size,
                has_more=(skip + len(wishes)) < total_items,
            ),
        )

    if current_user.isadmin:
        # Admin: get all wishes with pagination
        result = await db.execute(
            select(models.Wish)
            .options(selectinload(models.Wish.userinfo), selectinload(models.Wish.wish_list))
            .order_by(models.Wish.id.desc())
            .offset(skip)
            .limit(page_size)
        )
        wishes = result.scalars().all()
        return PaginatedWishResponse(
            data=[WishResponse(**_build_wish_response(w)) for w in wishes],
            pagination=Pagination(
                total_items=total_items,
                total_pages=(total_items + page_size - 1) // page_size,
                current_page=page,
                page_size=page_size,
                skip=skip,
                limit=page_size,
                has_more=(skip + len(wishes)) < total_items,
            ),
        )


@router.post("/create", response_model=WishResponse, status_code=status.HTTP_201_CREATED)
async def create_wish(
    wish_data: WishCreate,
    db: Annotated[AsyncSession, Depends(get_db)],
    current_user: Annotated[models.User, Depends(get_current_user_api)],
):

    # Step 1: Verify the user exists
    existing_user = await db.execute(select(models.User).where(models.User.id == wish_data.user_id))
    result = existing_user.scalar_one_or_none()
    if not result:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"User with id {wish_data.user_id} not found. Create user first via POST /api/createuser/",
        )

    # step 1.1 verify if logged in user is only creating wish for his userid and not for other users

    if current_user.id != wish_data.user_id:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail=f"You can only create wishes for your own user id {current_user.id}.",
        )

    # Step 2: Prepare wish_items (do not commit yet)
    wish_items = [
        models.WishItem(name=name, item1=items.item1, item2=items.item2, item3=items.item3)
        for name, items in wish_data.wish_list.items()
    ]

    # Step 3: Prepare Wish (do not commit yet)
    new_wish = models.Wish(
        astrology_message=wish_data.astrology_message,
        status=wish_data.status,
        wish_list=wish_items,
        user_id=current_user.id,  # use current_user.id instead of wish_data.user_id to enforce ownership
    )
    db.add(new_wish)
    await db.flush()  # Assigns IDs but does not commit
    await db.refresh(new_wish)

    # Step 4: Re-query the wish with relationships eagerly loaded
    result = await db.execute(
        select(models.Wish)
        .options(selectinload(models.Wish.userinfo), selectinload(models.Wish.wish_list))
        .where(models.Wish.id == new_wish.id)
    )
    wish_with_rels = result.scalar_one()

    # Step 5: Build response dict via shared helper
    response_data = _build_wish_response(wish_with_rels)

    # Step 6: Validate response using WishResponse
    WishResponse.model_validate(response_data)

    # Step 7: Commit only if validation passes
    await db.commit()
    await db.refresh(new_wish, attribute_names=["astrology_message", "status", "wish_list", "user_id"])
    return response_data


@router.put(
    "/{user_id}",
    response_model=list[WishResponse],
    status_code=status.HTTP_200_OK,
    summary="Update all wishes for a user",
)
async def wish_update(
    user_id: int,
    wish_data: WishUpdate,
    db: Annotated[AsyncSession, Depends(get_db)],
    current_user: Annotated[models.User, Depends(get_current_user_api)],
    wish_id: int | None = None,
):

    # Step 1: Verify the user exists
    existing_user = await db.execute(select(models.User).where(models.User.id == user_id))
    result = existing_user.scalar_one_or_none()
    if not result:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"User with id {user_id} not found. Create user first via POST /api/createuser/",
        )

    # step 1.1 verify if logged in user is only updating wishes for his own user id
    if not current_user.isadmin and current_user.id != user_id:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail=f"You can only update wishes for your own user id {current_user.id}.",
        )

    # Step 2: Get all wishes for this user and wish_id (if provided)
    # FIX: await db.execute() first, then call .scalars().all() on the CursorResult
    _q = await db.execute(
        select(models.Wish)
        .options(selectinload(models.Wish.wish_list), selectinload(models.Wish.userinfo))
        .where(
            models.Wish.user_id == user_id,
            models.Wish.id == wish_id,  # AND condition: both user_id and wish_id must match
        )
    )
    wishes = _q.scalars().all()
    if not wishes:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"No wishes found for user id {user_id} and wish id {wish_id}. or the wish id :{wish_id} is not related to the user:{user_id}.",
        )

    # Step 3: Update each existing wish (do NOT create new ones)
    for wish in wishes:
        wish.astrology_message = wish_data.astrology_message
        wish.status = wish_data.status
        # Replace wish items: clear old ones, add new ones
        wish.wish_list.clear()
        wish.wish_list.extend(
            [
                models.WishItem(name=name, item1=items.item1, item2=items.item2, item3=items.item3)
                for name, items in wish_data.wish_list.items()
            ]
        )

    await db.flush()
    for wish in wishes:
        await db.refresh(wish)

    # Step 4: Build & validate responses before committing
    responses = []
    for wish in wishes:
        resp = _build_wish_response(wish)
        WishResponse.model_validate(resp)
        responses.append(resp)

    # Step 5: Commit only if all validations pass
    await db.commit()
    for wish in wishes:
        await db.refresh(wish, attribute_names=["astrology_message", "status", "wish_list", "user_id"])
    return responses


# ── WishPatch schema — all fields optional (only send what you want to change) ─
@router.patch(
    "/{user_id}",
    response_model=list[WishResponse],
    status_code=status.HTTP_200_OK,
    summary="Partially update wishes for a user (only send fields you want to change)",
)
async def wish_patch(
    user_id: int,
    wish_data: WishPatch,
    db: Annotated[AsyncSession, Depends(get_db)],
    current_user: Annotated[models.User, Depends(get_current_user_api)],
    wish_id: int | None = None,
):

    # Step 1: Verify the user exists
    existing_user = await db.execute(select(models.User).where(models.User.id == user_id))
    result = existing_user.scalar_one_or_none()
    if not result:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"User with id {user_id} not found. Create user first via POST /api/createuser/",
        )

    # step 1.1 verify if logged in user is only updating wishes for his own user id
    if not current_user.isadmin and current_user.id != user_id:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail=f"You can only update wishes for your own user id {current_user.id}.",
        )

    # Step 2: Get wishes — both user_id AND wish_id must match
    # FIX: await db.execute() first, then call .scalars().all() on the CursorResult
    _q = await db.execute(
        select(models.Wish)
        .options(selectinload(models.Wish.wish_list), selectinload(models.Wish.userinfo))
        .where(
            models.Wish.user_id == user_id,
            models.Wish.id == wish_id,  # AND condition
        )
    )
    wishes = _q.scalars().all()
    if not wishes:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND, detail=f"Wish id {wish_id} not found for user id {user_id}."
        )

    # Step 3: Only update fields that were actually sent ← KEY difference vs PUT
    # exclude_unset=True → returns ONLY fields the user explicitly sent in the request body
    # e.g. if user sends {"status": "completed"}, update_data = {"status": "completed"} only
    # fields not sent (astrology_message, wish_list) are excluded entirely — not even None
    # model_dump is a method used for converting a Pydantic model instance into a dictionary.It allows you to extract the data from the model in a format that can be easily manipulated or used for further processing.
    # The exclude_unset=True parameter is an option that can be passed to the model_dump method to specify that only fields that have been explicitly set (i.e., those that were included in the original input data)
    # should be included in the resulting dictionary. This is useful for scenarios where you want to update only certain fields of an existing object without affecting others that were not provided in the update

    update_data = wish_data.model_dump(exclude_unset=True)

    for wish in wishes:
        if "astrology_message" in update_data:  # only update if sent
            wish.astrology_message = update_data["astrology_message"]
        if "status" in update_data:  # only update if sent
            wish.status = update_data["status"]
        if "wish_list" in update_data:  # only replace wish_list if sent
            wish.wish_list.clear()
            wish.wish_list.extend(
                [
                    models.WishItem(name=name, item1=items.item1, item2=items.item2, item3=items.item3)
                    for name, items in update_data["wish_list"].items()
                ]
            )

    await db.flush()
    for wish in wishes:
        await db.refresh(wish)

    # Step 4: Build & validate responses before committing
    responses = []
    for wish in wishes:
        resp = _build_wish_response(wish)
        WishResponse.model_validate(resp)
        responses.append(resp)

    # Step 5: Commit only if all validations pass
    await db.commit()
    for wish in wishes:
        await db.refresh(wish, attribute_names=["astrology_message", "status", "wish_list", "user_id"])
    return responses


@router.delete("/{wish_id}", status_code=status.HTTP_204_NO_CONTENT, summary="Delete a wish for a particular user")
async def delete_wish(
    db: Annotated[AsyncSession, Depends(get_db)],
    wish_id: int,
    user_id: int,
    current_user: Annotated[models.User, Depends(get_current_user_api)],
):
    # step 1.1 verify if logged in user is only creating wish for his userid and not for other users

    if current_user.id != user_id:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail=f"You can only delete wishes for your own user id {current_user.id}.",
        )
    if wish_id is not None:
        wish = await db.execute(select(models.Wish).where(models.Wish.id == wish_id))
        result = wish.scalar_one_or_none()
        if not result:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=f"Wish with id {wish_id} not found.")
        await db.delete(result)
        await db.commit()


@router.post(
    "/api/wishes/bulk",
    response_model=list[WishResponse],
    status_code=status.HTTP_201_CREATED,
    summary="Create multiple wishes in one request",
    description=(
        "Send a JSON **array** of wish objects.  All wishes are validated first — "
        "if any user_id is missing the entire batch is rejected (nothing is saved). "
        "On success every wish is committed atomically.\n\n"
        "**wish_list format** — keys are your list names, values are the three items:\n"
        "```json\n"
        '"wish_list": {\n'
        '  "Fitness": {"item1": "Dumbbells", "item2": "Mat",    "item3": "Bottle"},\n'
        '  "Travel":  {"item1": "Bag",       "item2": "Camera","item3": "Map"}\n'
        "}\n"
        "```"
    ),
)
async def create_wishes_bulk(
    wishes_data: list[WishCreate],
    db: Annotated[AsyncSession, Depends(get_db)],
    current_user: Annotated[models.User, Depends(get_current_user_api)],
):
    """
    Creates multiple wishes for one or more users in a single atomic request.

    CORRECT body (array of wish objects):
    [
      {
        "user_id": 1,
        "astrology_message": "this is a test wish 1",
        "status": "pending",
        "wish_list": {
          "Fitness":  {"item1": "Dumbbells", "item2": "Mat",    "item3": "Bottle"},
          "Personal": {"item1": "Notebook",  "item2": "Watch",  "item3": "Shoes"},
          "Official": {"item1": "Laptop",    "item2": "Mouse",  "item3": "Keyboard"}
        }
      },
      {
        "user_id": 1,
        "astrology_message": "this is a test wish 2",
        "status": "completed",
        "wish_list": {
          "Fitness": {"item1": "Dumbbells", "item2": "Mat",    "item3": "Bottle"},
          "Travel":  {"item1": "Bag",       "item2": "Camera", "item3": "Map"},
          "Home":    {"item1": "Sofa",      "item2": "Table",  "item3": "Lamp"}
        }
      }
    ]

    NOTE — wish_list keys are your list names directly (e.g. "Fitness", "Travel").
    Do NOT wrap them in an extra dict level like {"additionalProp1": {"Fitness": {...}}}.
    """
    if not wishes_data:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST, detail="Request body must be a non-empty array of wish objects."
        )

    # ── Pass 1: verify ALL users exist before touching the DB ─────────────────
    for idx, wd in enumerate(wishes_data):
        exists = await db.execute(select(models.User).where(models.User.id == wd.user_id))
        result = exists.scalar_one_or_none()
        if not result:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail=f"Wish [{idx}]: user_id={wd.user_id} not found. Create the user first via POST /api/createuser/",
            )

    # ── Pass 2: create & flush all wishes (no commit yet) ────────────────────
    new_wishes: list[models.Wish] = []
    for wd in wishes_data:
        wish_items = [
            models.WishItem(name=name, item1=items.item1, item2=items.item2, item3=items.item3)
            for name, items in wd.wish_list.items()
        ]
        new_wish = models.Wish(
            astrology_message=wd.astrology_message,
            status=wd.status,
            wish_list=wish_items,
            user_id=wd.user_id,
        )
        db.add(new_wish)
        await db.flush()
        await db.refresh(new_wish)
        new_wishes.append(new_wish)

    # ── Pass 3: build & validate all responses before committing ─────────────
    responses = []
    for new_wish in new_wishes:
        resp = _build_wish_response(new_wish)
        WishResponse.model_validate(resp)  # raises if anything is wrong
        responses.append(resp)

    # ── Pass 4: commit only when everything is valid ──────────────────────────
    await db.commit()
    for new_wish in new_wishes:
        await db.refresh(new_wish)

    return responses
