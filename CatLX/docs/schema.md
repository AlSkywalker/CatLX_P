# CatLX Database Schema (Django Models)

## accounts_profile
- id: bigint PK
- user_id: FK -> auth_user.id (one-to-one)
- phone_number: varchar(32)

## announcements_announcement
- id: bigint PK
- title: varchar(140)
- description: text
- category: varchar(16) [lost|found|adoption]
- date_time: timestamp
- address: varchar(255)
- map_lat: numeric(9,6)
- map_lng: numeric(9,6)
- district: varchar(120)
- contact_phone: varchar(32)
- created_by_id: FK -> auth_user.id
- status: varchar(16) [active|resolved]
- created_at: timestamp

## announcements_announcementphoto
- id: bigint PK
- announcement_id: FK -> announcements_announcement.id
- image: varchar (media path)
- uploaded_at: timestamp

## comments_comment
- id: bigint PK
- announcement_id: FK -> announcements_announcement.id
- author_id: FK -> auth_user.id
- body: text
- created_at: timestamp

## chat_chatthread
- id: bigint PK
- announcement_id: FK -> announcements_announcement.id
- user1_id: FK -> auth_user.id
- user2_id: FK -> auth_user.id
- created_at: timestamp

## chat_message
- id: bigint PK
- thread_id: FK -> chat_chatthread.id
- sender_id: FK -> auth_user.id
- body: text
- created_at: timestamp