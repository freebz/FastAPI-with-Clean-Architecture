# 코드 9.19 migrations/versions/2025_08_10_1913-5ee4d1416e67_add_note_tag.py

--생략--
def upgrade() -> None:
    op.create_table(
        "Note",
        --생략--
    )
    op.create_table(
        "Tag",
        --생략--
    )
    op.create_table(
        "Note_Tag",
        --생략--
        sa.ForeignKeyConstraint(['note_id'], ['Note.id'], ),
        sa.ForeignKeyConstraint(['tag_id'], ['Tag.id'], )
    )

def downgrade() -> None:
    op.drop_table('Note_Tag')
    op.drop_table('Tag')
    op.drop_table('Note')